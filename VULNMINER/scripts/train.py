"""SEMMA Modify/Model/Assess: transforma, ajusta hiperparámetros, compara, evalúa y serializa modelos."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import joblib
from joblib import Parallel, delayed
import numpy as np
import pandas as pd
import sklearn
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import GroupKFold, StratifiedKFold
from sklearn.multiclass import OneVsRestClassifier
from sklearn.naive_bayes import ComplementNB
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.svm import LinearSVC
from sklearn.utils.class_weight import compute_sample_weight

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]
from real_code_metrics import ALERT_PROVENANCES, evaluate_real_code
from vulnminer.catalog import (
    API_2023,
    EXCLUDED_CATEGORIES,
    MIN_EVALUATED_TEST_SUPPORT,
    MIN_EVALUATED_TRAIN_SUPPORT,
    OWASP_2025,
)
from vulnminer.dataset import load_real_code, remove_label_clues
from vulnminer.features import make_vectorizer
from vulnminer.splitting import (
    SAFE_PROJECTS_PROVENANCE,
    SEED,
    SPLITS,
    is_train_only,
    load_or_create_splits,
    split_frames,
    validate_splits,
)

DEFAULT_THRESHOLD = 0.40
THRESHOLD_GRID = (0.30, 0.35, 0.40, 0.45, 0.50, 0.55)
# El corpus está ordenado por fuente: sin mezclar, una fuente entera cae en un solo pliegue y
# descalibra el SVM (F1 macro de validación 0,59 en lugar de 0,85).
CALIBRATION_FOLDS = StratifiedKFold(n_splits=3, shuffle=True, random_state=SEED)
# Código corriente que se admite señalar por error: cuánto con un aviso y cuánto con un bloqueo.
MAX_FALSE_ALARM_RATE = {"warning": 0.05, "blocking": 0.01}


def tags(value: str) -> list[str]:
    return [t for t in str(value).split(";") if t]


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def git_commit() -> str:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )
    except (OSError, subprocess.SubprocessError):
        return "unknown"
    return result.stdout.strip() or "unknown"


def eval_binary(y_true, y_pred) -> dict:
    labels = ["safe", "vulnerable"]
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision_macro": float(
            precision_score(y_true, y_pred, average="macro", zero_division=0)
        ),
        "recall_macro": float(
            recall_score(y_true, y_pred, average="macro", zero_division=0)
        ),
        "f1_macro": float(f1_score(y_true, y_pred, average="macro", zero_division=0)),
        "precision_vulnerable": float(
            precision_score(y_true, y_pred, pos_label="vulnerable", zero_division=0)
        ),
        "recall_vulnerable": float(
            recall_score(y_true, y_pred, pos_label="vulnerable", zero_division=0)
        ),
        "f1_vulnerable": float(
            f1_score(y_true, y_pred, pos_label="vulnerable", zero_division=0)
        ),
        "confusion_matrix_labels_safe_vulnerable": confusion_matrix(
            y_true, y_pred, labels=labels
        ).tolist(),
        "classification_report": classification_report(
            y_true, y_pred, labels=labels, output_dict=True, zero_division=0
        ),
    }


def bootstrap_f1_ci(
    y_true, y_pred, iterations: int = 1000, seed: int = 42
) -> list[float]:
    """Intervalo percentil 95% de F1 macro por remuestreo de filas."""
    true = np.asarray(y_true) == "vulnerable"
    predicted = np.asarray(y_pred) == "vulnerable"
    if len(true) < 2:
        return [0.0, 0.0]
    rng = np.random.default_rng(seed)
    values: list[float] = []
    for _ in range(iterations):
        indices = rng.integers(0, len(true), len(true))
        # Igual que f1_score(average="macro"), a partir de los conteos, mucho más rápido.
        sample_true, sample_predicted = true[indices], predicted[indices]
        errors = int((sample_true != sample_predicted).sum())
        hits = int((sample_true & sample_predicted).sum())
        correct = (hits, len(true) - errors - hits)
        values.append(
            float(np.mean([2 * n / (2 * n + errors) for n in correct if n + errors]))
        )
    return [
        round(float(np.percentile(values, 2.5)), 4),
        round(float(np.percentile(values, 97.5)), 4),
    ]


def multi_eval(y_true: np.ndarray, y_pred: np.ndarray, classes: list[str]) -> dict:
    active = np.where(y_true.sum(axis=0) > 0)[0]
    if not len(active):
        return {
            "precision_micro": 0.0,
            "recall_micro": 0.0,
            "f1_micro": 0.0,
            "f1_macro_active": 0.0,
            "exact_match": 0.0,
            "per_category": {},
        }
    yy, pp = y_true[:, active], y_pred[:, active]
    per_category = {}
    for j, i in enumerate(active):
        per_category[classes[i]] = {
            "precision": float(precision_score(yy[:, j], pp[:, j], zero_division=0)),
            "recall": float(recall_score(yy[:, j], pp[:, j], zero_division=0)),
            "f1-score": float(f1_score(yy[:, j], pp[:, j], zero_division=0)),
            "support": int(yy[:, j].sum()),
        }
    return {
        "precision_micro": float(
            precision_score(yy, pp, average="micro", zero_division=0)
        ),
        "recall_micro": float(recall_score(yy, pp, average="micro", zero_division=0)),
        "f1_micro": float(f1_score(yy, pp, average="micro", zero_division=0)),
        "f1_macro_active": float(f1_score(yy, pp, average="macro", zero_division=0)),
        "exact_match": float((yy == pp).all(axis=1).mean()),
        "per_category": per_category,
    }


def build_binary_estimator(algorithm: str, params: dict):
    if algorithm == "logistic_regression":
        return LogisticRegression(
            max_iter=1500,
            class_weight="balanced",
            C=params["C"],
            random_state=SEED,
        )
    if algorithm == "linear_svm":
        return CalibratedClassifierCV(
            estimator=LinearSVC(
                C=params["C"],
                class_weight="balanced",
                max_iter=3000,
                random_state=SEED,
            ),
            method="sigmoid",
            cv=CALIBRATION_FOLDS,
        )
    if algorithm == "random_forest":
        return RandomForestClassifier(
            n_estimators=params["n_estimators"],
            max_depth=params["max_depth"],
            min_samples_leaf=2,
            class_weight="balanced_subsample",
            random_state=SEED,
            n_jobs=1,
        )
    if algorithm == "complement_nb":
        return ComplementNB(alpha=params["alpha"])
    raise ValueError(f"Algoritmo binario desconocido: {algorithm}")


def build_multilabel_estimator(algorithm: str, params: dict):
    if algorithm == "ovr_logistic_regression":
        base = LogisticRegression(
            max_iter=1500,
            class_weight="balanced",
            C=params["C"],
            random_state=SEED,
        )
    elif algorithm == "ovr_linear_svm":
        base = CalibratedClassifierCV(
            estimator=LinearSVC(
                C=params["C"],
                class_weight="balanced",
                max_iter=3000,
                random_state=SEED,
            ),
            method="sigmoid",
            cv=CALIBRATION_FOLDS,
        )
    elif algorithm == "ovr_complement_nb":
        base = ComplementNB(alpha=params["alpha"])
    else:
        raise ValueError(f"Algoritmo multietiqueta desconocido: {algorithm}")
    return OneVsRestClassifier(base, n_jobs=1)


def _relative(path: Path) -> str:
    """Ruta desde la raíz de VULNMINER, para no publicar carpetas locales."""
    path = path.resolve()
    return str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else path.name


def learning_rows(curated: pd.DataFrame, real: pd.DataFrame) -> pd.DataFrame:
    """Filas de las que aprende el modelo: las curadas, sin pistas de etiqueta, y las reales.

    Las falsas alarmas son muchas más que las alertas reales; dentro de cada fuente ambas pesan
    lo mismo.
    """
    curated = curated.assign(code=curated["code"].astype(str).map(remove_label_clues))
    rows = pd.concat([curated, real], ignore_index=True)
    rows["weight"] = 1.0
    alerts = rows[rows["provenance"].isin(ALERT_PROVENANCES)]
    for _, source in alerts.groupby("provenance"):
        rows.loc[source.index, "weight"] = compute_sample_weight("balanced", source["label"])
    return rows


def vulnerable_scores(classifier, X) -> np.ndarray:
    return classifier.predict_proba(X)[:, list(classifier.classes_).index("vulnerable")]


def _binary_trial(
    algo: str, params: dict, X_train, rows: pd.DataFrame, X_val, y_val, X_real, real: pd.DataFrame
) -> dict:
    print(f"[tune:binary] {algo} {params}", file=sys.stderr, flush=True)
    clf = build_binary_estimator(algo, params)
    clf.fit(X_train, rows["label"], sample_weight=rows["weight"])
    metrics = eval_binary(y_val, clf.predict(X_val))
    metrics["real_code"] = evaluate_real_code(real, vulnerable_scores(clf, X_real), intervals=False)
    metrics["selection_score"] = float(
        np.mean(
            [
                metrics["f1_macro"],
                metrics["real_code"]["fix_pairs"]["accuracy"],
                metrics["real_code"]["semgrep_alerts"]["auc"],
            ]
        )
    )
    return {
        "task": "binary",
        "algorithm": algo,
        "hyperparameters": params,
        "threshold": 0.50,
        "metrics": metrics,
    }


def tune_binary_models(
    X_train, rows: pd.DataFrame, X_val, y_val, X_real, real: pd.DataFrame, jobs: int = 1
) -> tuple[dict, list[dict]]:
    grid = [
        ("logistic_regression", {"C": c}) for c in (0.25, 0.5, 1.0, 2.0, 4.0)
    ] + [
        ("linear_svm", {"C": c}) for c in (0.1, 0.25, 0.5, 1.0, 2.0)
    ] + [
        ("random_forest", {"n_estimators": n, "max_depth": d})
        for n, d in ((100, 25), (150, 40))
    ] + [
        ("complement_nb", {"alpha": a}) for a in (0.1, 0.25, 0.5, 1.0)
    ]

    best_per_algo: dict[str, dict] = {}
    # Parallel conserva el orden de la rejilla: el resultado no depende de `jobs`.
    all_trials: list[dict] = Parallel(n_jobs=jobs)(
        delayed(_binary_trial)(algo, params, X_train, rows, X_val, y_val, X_real, real)
        for algo, params in grid
    )

    for trial in all_trials:
        algo, score = trial["algorithm"], trial["metrics"]["selection_score"]
        prev = best_per_algo.get(algo)
        if prev is None or score > prev["metrics"]["selection_score"]:
            best_per_algo[algo] = trial

    return best_per_algo, all_trials


def _multilabel_trial(
    task_name: str, algo: str, params: dict, X_train, y_train, X_val, y_val, classes: list[str]
) -> dict:
    print(f"[tune:{task_name}] {algo} {params}", file=sys.stderr, flush=True)
    clf = build_multilabel_estimator(algo, params)
    clf.fit(X_train, y_train)
    probas = clf.predict_proba(X_val)
    best_thr = DEFAULT_THRESHOLD
    best_scores = None
    for thr in THRESHOLD_GRID:
        scores = multi_eval(y_val, (probas >= thr).astype(int), classes)
        key = (scores["f1_macro_active"], scores["f1_micro"])
        if best_scores is None or key > (
            best_scores["f1_macro_active"],
            best_scores["f1_micro"],
        ):
            best_thr = thr
            best_scores = scores
    return {
        "task": task_name,
        "algorithm": algo,
        "hyperparameters": params,
        "threshold": best_thr,
        "metrics": best_scores,
    }


def tune_multilabel_models(
    task_name: str, X_train, y_train, X_val, y_val, classes: list[str], jobs: int = 1
) -> tuple[dict, list[dict]]:
    grid = [
        ("ovr_logistic_regression", {"C": c}) for c in (0.5, 1.0, 2.0, 4.0)
    ] + [
        ("ovr_linear_svm", {"C": c}) for c in (0.25, 0.5, 1.0, 2.0)
    ] + [
        ("ovr_complement_nb", {"alpha": a}) for a in (0.1, 0.35, 1.0)
    ]

    best_per_algo: dict[str, dict] = {}
    all_trials: list[dict] = Parallel(n_jobs=jobs)(
        delayed(_multilabel_trial)(
            task_name, algo, params, X_train, y_train, X_val, y_val, classes
        )
        for algo, params in grid
    )

    for trial in all_trials:
        algo, best_scores = trial["algorithm"], trial["metrics"]
        prev = best_per_algo.get(algo)
        key = (best_scores["f1_macro_active"], best_scores["f1_micro"])
        if prev is None or key > (
            prev["metrics"]["f1_macro_active"],
            prev["metrics"]["f1_micro"],
        ):
            best_per_algo[algo] = trial

    return best_per_algo, all_trials


def _scores_for_unseen_projects(algo: str, params: dict, X, rows: pd.DataFrame, held) -> np.ndarray:
    learned = np.setdiff1d(np.arange(len(rows)), held)
    clf = build_binary_estimator(algo, params)
    clf.fit(
        X[learned], rows["label"].iloc[learned], sample_weight=rows["weight"].iloc[learned]
    )
    return vulnerable_scores(clf, X[held])


def select_thresholds(algo: str, params: dict, X, rows: pd.DataFrame, jobs: int = 1) -> dict:
    """Umbrales de aviso y de bloqueo según cómo puntúa código corriente que el modelo no vio.

    Cada fragmento lo puntúa un modelo entrenado sin ningún archivo de su proyecto.
    """
    ordinary = np.flatnonzero(rows["provenance"] == SAFE_PROJECTS_PROVENANCE)
    projects = rows["source_id"].iloc[ordinary].str.split(":").str[0].to_numpy()
    folds = GroupKFold(n_splits=5).split(ordinary, groups=projects)
    scores = np.concatenate(
        Parallel(n_jobs=jobs)(
            delayed(_scores_for_unseen_projects)(algo, params, X, rows, ordinary[held])
            for _, held in folds
        )
    )
    return {
        "ordinary_fragments": len(ordinary),
        "ordinary_projects": len(set(projects)),
        **thresholds_for(scores),
    }


def thresholds_for(scores: np.ndarray) -> dict:
    """Puntaje que solo supera la proporción admitida de fragmentos corrientes."""
    return {
        name: {
            "max_false_alarm_rate": rate,
            "threshold": round(float(np.quantile(scores, 1 - rate)), 4),
        }
        for name, rate in MAX_FALSE_ALARM_RATE.items()
    }


def _category_status(
    catalog: dict[str, str],
    train_vuln_public: pd.DataFrame,
    test_vuln_public: pd.DataFrame,
    column: str,
) -> tuple[list[str], list[str], dict[str, dict]]:
    train_counts: dict[str, int] = defaultdict(int)
    for val in train_vuln_public[column]:
        for tag in tags(val):
            train_counts[tag] += 1
    test_counts: dict[str, int] = defaultdict(int)
    for val in test_vuln_public[column]:
        for tag in tags(val):
            test_counts[tag] += 1

    evaluated: list[str] = []
    not_evaluated: list[str] = []
    status_map: dict[str, dict] = {}
    for code, name in catalog.items():
        tr_n = train_counts[code]
        te_n = test_counts[code]
        if code in EXCLUDED_CATEGORIES:
            not_evaluated.append(code)
            status_map[code] = {
                "name": name,
                "status": "no evaluada",
                "train_public_support": tr_n,
                "test_public_support": te_n,
                "reason": EXCLUDED_CATEGORIES[code],
            }
        elif tr_n >= MIN_EVALUATED_TRAIN_SUPPORT and te_n >= MIN_EVALUATED_TEST_SUPPORT:
            evaluated.append(code)
            status_map[code] = {
                "name": name,
                "status": "evaluada",
                "train_public_support": tr_n,
                "test_public_support": te_n,
            }
        else:
            not_evaluated.append(code)
            status_map[code] = {
                "name": name,
                "status": "no evaluada",
                "train_public_support": tr_n,
                "test_public_support": te_n,
                "reason": (
                    f"Soporte público insuficiente (train={tr_n} < {MIN_EVALUATED_TRAIN_SUPPORT} "
                    f"o test={te_n} < {MIN_EVALUATED_TEST_SUPPORT}); requiere datos adicionales o revisión contextual/dinámica."
                ),
            }
    return sorted(evaluated), sorted(not_evaluated), status_map


def train(
    dataset: Path = ROOT / "data/vulnerabilities.csv",
    output: Path = ROOT / "models",
    reports: Path = ROOT / "reports",
    splits: Path = ROOT / "data/splits.csv",
    real_code: Path = ROOT / "data/real_code.csv",
    seed: int = SEED,
    jobs: int = 1,
) -> dict:
    dataset = Path(dataset)
    output = Path(output)
    reports = Path(reports)
    splits = Path(splits)
    df = pd.read_csv(dataset).fillna("")
    manifest = load_or_create_splits(df, splits, seed=seed)
    split_summary = validate_splits(df, manifest)
    train_frame, public_validation, public_test = split_frames(df, manifest)
    train_only = is_train_only(train_frame)
    public_train = train_frame[~train_only].reset_index(drop=True)
    extra = train_frame[train_only].reset_index(drop=True)
    public = pd.concat(
        [public_train, public_validation, public_test], ignore_index=True
    )
    teacher = extra[extra["provenance"] == "Dataset profesor (muestra deduplicada)"]
    safe_projects = extra[extra["provenance"] == SAFE_PROJECTS_PROVENANCE]
    synthetic = extra[extra["synthetic"].astype(str).str.lower().isin(["true", "1"])]
    real = load_real_code(real_code)
    real_train, real_validation, real_test = (
        real[real["split"] == split].reset_index(drop=True) for split in SPLITS
    )

    # 1. Ajuste y comparación de clasificadores binarios sobre el conjunto de validación.
    tuning_rows = learning_rows(train_frame, real_train)
    val_vec = make_vectorizer()
    X_tr_bin = val_vec.fit_transform(tuning_rows["code"])
    X_val_bin = val_vec.transform(public_validation["code"].astype(str))
    X_real_val = val_vec.transform(real_validation["code"])
    y_val_bin = public_validation["label"].astype(str).to_numpy()

    binary_best_by_algo, binary_trials = tune_binary_models(
        X_tr_bin, tuning_rows, X_val_bin, y_val_bin, X_real_val, real_validation, jobs
    )
    chosen_binary = max(
        binary_best_by_algo.values(), key=lambda item: item["metrics"]["selection_score"]
    )

    # 2. Determinar categorías evaluadas vs no evaluadas con soporte público real.
    final_public_train = pd.concat([public_train, public_validation], ignore_index=True)
    vuln_train_public = final_public_train[final_public_train["label"] == "vulnerable"]
    vuln_test_public = public_test[public_test["label"] == "vulnerable"].copy()

    evaluated_owasp, not_evaluated_owasp, owasp_status = _category_status(
        OWASP_2025, vuln_train_public, vuln_test_public, "owasp_categories"
    )
    evaluated_api, not_evaluated_api, api_status = _category_status(
        API_2023, vuln_train_public, vuln_test_public, "api_categories"
    )

    owasp_mlb = MultiLabelBinarizer(classes=evaluated_owasp).fit([[]])
    api_mlb = MultiLabelBinarizer(classes=evaluated_api).fit([[]])

    # 3. Ajuste y comparación de clasificadores multietiqueta (OWASP 2025 y API 2023) en validación.
    vuln_tr_sub = tuning_rows[tuning_rows["label"] == "vulnerable"].reset_index(drop=True)
    vuln_val_sub = public_validation[public_validation["label"] == "vulnerable"].reset_index(drop=True)

    multi_val_vec = make_vectorizer()
    X_tr_multi = multi_val_vec.fit_transform(vuln_tr_sub["code"].astype(str))
    X_val_multi = multi_val_vec.transform(vuln_val_sub["code"].astype(str))

    y_owasp_tr_sub = owasp_mlb.transform(
        [[t for t in tags(x) if t in evaluated_owasp] for x in vuln_tr_sub["owasp_categories"]]
    )
    y_owasp_val_sub = owasp_mlb.transform(
        [[t for t in tags(x) if t in evaluated_owasp] for x in vuln_val_sub["owasp_categories"]]
    )
    y_api_tr_sub = api_mlb.transform(
        [[t for t in tags(x) if t in evaluated_api] for x in vuln_tr_sub["api_categories"]]
    )
    y_api_val_sub = api_mlb.transform(
        [[t for t in tags(x) if t in evaluated_api] for x in vuln_val_sub["api_categories"]]
    )

    owasp_best_by_algo, owasp_trials = tune_multilabel_models(
        "owasp_2025", X_tr_multi, y_owasp_tr_sub, X_val_multi, y_owasp_val_sub, evaluated_owasp, jobs
    )
    chosen_owasp = max(
        owasp_best_by_algo.values(),
        key=lambda item: (
            item["metrics"]["f1_macro_active"],
            item["metrics"]["f1_micro"],
        ),
    )

    api_best_by_algo, api_trials = tune_multilabel_models(
        "api_2023", X_tr_multi, y_api_tr_sub, X_val_multi, y_api_val_sub, evaluated_api, jobs
    )
    chosen_api = max(
        api_best_by_algo.values(),
        key=lambda item: (
            item["metrics"]["f1_macro_active"],
            item["metrics"]["f1_micro"],
        ),
    )

    # 4. Reentrenamiento final con train + validation y evaluación en test independiente.
    final_frame = learning_rows(
        pd.concat([final_public_train, extra], ignore_index=True),
        pd.concat([real_train, real_validation], ignore_index=True),
    )
    final_vec = make_vectorizer()
    X_final = final_vec.fit_transform(final_frame["code"])
    binary_choice = (chosen_binary["algorithm"], chosen_binary["hyperparameters"])
    thresholds = select_thresholds(*binary_choice, X_final, final_frame, jobs)
    classifier = build_binary_estimator(*binary_choice)
    classifier.fit(X_final, final_frame["label"], sample_weight=final_frame["weight"])
    binary_model = Pipeline([("features", final_vec), ("classifier", classifier)])
    binary_train_pred = binary_model.predict(final_public_train["code"].astype(str))
    binary_pred = binary_model.predict(public_test["code"].astype(str))
    vulnerable_prob = vulnerable_scores(binary_model, public_test["code"].astype(str))

    all_public_test = public_test.reset_index(drop=True)
    binary_by_lang = {}
    for lang, grp in all_public_test.groupby("language"):
        idx = grp.index.to_numpy()
        scores = eval_binary(grp["label"].astype(str), binary_pred[idx])
        scores["f1_macro_ci95"] = bootstrap_f1_ci(
            grp["label"].astype(str), binary_pred[idx]
        )
        binary_by_lang[str(lang)] = {"support": int(len(grp)), **scores}

    binary_by_prov = {}
    for prov, grp in all_public_test.groupby("provenance"):
        idx = grp.index.to_numpy()
        scores = eval_binary(grp["label"].astype(str), binary_pred[idx])
        scores["f1_macro_ci95"] = bootstrap_f1_ci(
            grp["label"].astype(str), binary_pred[idx]
        )
        binary_by_prov[str(prov)] = {"support": int(len(grp)), **scores}

    binary_by_framework = {}
    for framework, grp in all_public_test.groupby("framework"):
        if not str(framework).strip():
            continue
        idx = grp.index.to_numpy()
        scores = eval_binary(grp["label"].astype(str), binary_pred[idx])
        scores["f1_macro_ci95"] = bootstrap_f1_ci(
            grp["label"].astype(str), binary_pred[idx]
        )
        binary_by_framework[str(framework)] = {"support": int(len(grp)), **scores}

    vuln_train = final_frame[final_frame["label"] == "vulnerable"].reset_index(drop=True)
    y_owasp_train = owasp_mlb.transform(
        [[t for t in tags(x) if t in evaluated_owasp] for x in vuln_train["owasp_categories"]]
    )
    y_api_train = api_mlb.transform(
        [[t for t in tags(x) if t in evaluated_api] for x in vuln_train["api_categories"]]
    )

    owasp_model = Pipeline(
        [
            ("features", make_vectorizer()),
            (
                "classifier",
                build_multilabel_estimator(
                    chosen_owasp["algorithm"], chosen_owasp["hyperparameters"]
                ),
            ),
        ]
    ).fit(vuln_train["code"].astype(str), y_owasp_train)

    api_model = Pipeline(
        [
            ("features", make_vectorizer()),
            (
                "classifier",
                build_multilabel_estimator(
                    chosen_api["algorithm"], chosen_api["hyperparameters"]
                ),
            ),
        ]
    ).fit(vuln_train["code"].astype(str), y_api_train)

    owasp_test_y = owasp_mlb.transform(
        [[t for t in tags(x) if t in evaluated_owasp] for x in vuln_test_public["owasp_categories"]]
    )
    api_test_y = api_mlb.transform(
        [[t for t in tags(x) if t in evaluated_api] for x in vuln_test_public["api_categories"]]
    )
    owasp_scores = owasp_model.predict_proba(vuln_test_public["code"].astype(str))
    api_scores = api_model.predict_proba(vuln_test_public["code"].astype(str))
    owasp_thr = float(chosen_owasp["threshold"])
    api_thr = float(chosen_api["threshold"])
    owasp_pred = (owasp_scores >= owasp_thr).astype(int)
    api_pred = (api_scores >= api_thr).astype(int)

    owasp_eval = multi_eval(owasp_test_y, owasp_pred, evaluated_owasp)
    api_eval = multi_eval(api_test_y, api_pred, evaluated_api)

    real_vulnerable = real_test[real_test["label"] == "vulnerable"]
    real_categories = {
        standard: multi_eval(
            binarizer.transform(
                [[t for t in tags(x) if t in classes] for x in real_vulnerable[column]]
            ),
            (model.predict_proba(real_vulnerable["code"]) >= threshold).astype(int),
            classes,
        )
        for standard, column, model, binarizer, classes, threshold in (
            ("owasp", "owasp_categories", owasp_model, owasp_mlb, evaluated_owasp, owasp_thr),
            ("api", "api_categories", api_model, api_mlb, evaluated_api, api_thr),
        )
    }

    metrics = {
        "dataset": str(dataset.relative_to(ROOT))
        if dataset.is_relative_to(ROOT)
        else str(dataset),
        "public_records": int(len(public)),
        "public_by_provenance": {
            str(k): int(v) for k, v in public["provenance"].value_counts().items()
        },
        "public_by_language": {
            str(k): int(v) for k, v in public["language"].value_counts().items()
        },
        "public_by_framework": {
            str(k): int(v)
            for k, v in public["framework"].value_counts().items()
            if str(k)
        },
        "test_by_framework": {
            str(k): int(v)
            for k, v in public_test["framework"].value_counts().items()
            if str(k)
        },
        "synthetic_training_records": int(len(synthetic)),
        "teacher_training_records": int(len(teacher)),
        "assumed_safe_training_records": int(len(safe_projects)),
        "real_code_records": {
            split: int(count) for split, count in real["split"].value_counts().items()
        },
        "train_public_records": int(len(public_train)),
        "validation_public_records": int(len(public_validation)),
        "test_public_records": int(len(public_test)),
        "test_languages": {
            str(k): int(v) for k, v in public_test["language"].value_counts().items()
        },
        "split": (
            "70/15/15 estratificado por fuente/lenguaje/categoría y agrupado por split_group; "
            "la asignación se carga desde data/splits.csv y no comparte códigos entre "
            "particiones. Muestras sintéticas y del docente solo en entrenamiento."
        ),
        "splits": split_summary,
        "split_manifest": _relative(splits),
        "dataset_sha256": file_sha256(dataset),
        "splits_sha256": file_sha256(splits),
        "real_code_sha256": file_sha256(real_code),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "git_commit": git_commit(),
        "excluded_categories": EXCLUDED_CATEGORIES,
        "seed": seed,
        "selection_criteria": {
            "binary": (
                "Mayor promedio, en validación, de F1 macro sobre el corpus curado, acierto en "
                "pares antes/después de arreglos reales y AUC sobre alertas de proyectos reales."
            ),
            "multilabel": "Mayor F1 macro en categorías activas de validación con desempate por F1 micro (ajustando hiperparámetros y umbral).",
        },
        "comparison": {
            algo: {
                "best_hyperparameters": info["hyperparameters"],
                **info["metrics"],
            }
            for algo, info in binary_best_by_algo.items()
        },
        "owasp_comparison": {
            algo: {
                "best_hyperparameters": info["hyperparameters"],
                "best_threshold": info["threshold"],
                **info["metrics"],
            }
            for algo, info in owasp_best_by_algo.items()
        },
        "api_comparison": {
            algo: {
                "best_hyperparameters": info["hyperparameters"],
                "best_threshold": info["threshold"],
                **info["metrics"],
            }
            for algo, info in api_best_by_algo.items()
        },
        "selected_binary_model": chosen_binary["algorithm"],
        "selected_binary_hyperparameters": chosen_binary["hyperparameters"],
        "selected_owasp_model": chosen_owasp["algorithm"],
        "selected_owasp_hyperparameters": chosen_owasp["hyperparameters"],
        "selected_api_model": chosen_api["algorithm"],
        "selected_api_hyperparameters": chosen_api["hyperparameters"],
        "binary_train_eval": eval_binary(
            final_public_train["label"].astype(str), binary_train_pred
        ),
        "binary_validation_best": chosen_binary["metrics"],
        "binary_test": eval_binary(public_test["label"].astype(str), binary_pred),
        "binary_test_by_language": binary_by_lang,
        "binary_test_by_provenance": binary_by_prov,
        "binary_test_by_framework": binary_by_framework,
        "owasp_multilabel_test": owasp_eval,
        "api_multilabel_test": api_eval,
        "category_threshold": owasp_thr,
        "owasp_threshold": owasp_thr,
        "api_threshold": api_thr,
        "warning_threshold": thresholds["warning"]["threshold"],
        "blocking_threshold": thresholds["blocking"]["threshold"],
        "threshold_selection": thresholds,
        "real_code_test": {
            **evaluate_real_code(real_test, vulnerable_scores(binary_model, real_test["code"])),
            "categories": real_categories,
        },
        "evaluated_owasp": evaluated_owasp,
        "not_evaluated_owasp": not_evaluated_owasp,
        "evaluated_api": evaluated_api,
        "not_evaluated_api": not_evaluated_api,
        "owasp_category_status": owasp_status,
        "api_category_status": api_status,
        "owasp_public_test_support": {
            evaluated_owasp[i]: int(owasp_test_y[:, i].sum())
            for i in range(len(evaluated_owasp))
            if owasp_test_y[:, i].sum() > 0
        },
        "api_public_test_support": {
            evaluated_api[i]: int(api_test_y[:, i].sum())
            for i in range(len(evaluated_api))
            if api_test_y[:, i].sum() > 0
        },
        "limitation": (
            "Las categorías declaradas como 'no evaluada' no cuentan con soporte público suficiente "
            "o requieren análisis dinámico/contextual y no se asignan automáticamente. "
            "Las correspondencias CWE-OWASP son mapeos orientativos documentados."
        ),
        "python": sys.version.split()[0],
        "scikit_learn": sklearn.__version__,
    }

    output.mkdir(parents=True, exist_ok=True)
    reports.mkdir(parents=True, exist_ok=True)
    bundle = {
        "binary_model": binary_model,
        "binary_classes": list(binary_model.named_steps["classifier"].classes_),
        "owasp_model": owasp_model,
        "owasp_classes": evaluated_owasp,
        "api_model": api_model,
        "api_classes": evaluated_api,
        "evaluated_owasp": evaluated_owasp,
        "not_evaluated_owasp": not_evaluated_owasp,
        "evaluated_api": evaluated_api,
        "not_evaluated_api": not_evaluated_api,
        "category_threshold": owasp_thr,
        "owasp_threshold": owasp_thr,
        "api_threshold": api_thr,
        "warning_threshold": thresholds["warning"]["threshold"],
        "blocking_threshold": thresholds["blocking"]["threshold"],
        "selected_binary_model": chosen_binary["algorithm"],
        "selected_binary_hyperparameters": chosen_binary["hyperparameters"],
        "selected_owasp_model": chosen_owasp["algorithm"],
        "selected_owasp_hyperparameters": chosen_owasp["hyperparameters"],
        "selected_api_model": chosen_api["algorithm"],
        "selected_api_hyperparameters": chosen_api["hyperparameters"],
        "training_provenance": (
            "OWASP Benchmark Java 1.2 + OWASP Benchmark Python 0.1 + "
            "Semgrep Community Rules + teacher sample + controlled config pairs + "
            "open source projects (assumed safe) + security fixes and labeled alerts from "
            "real projects (CVEfixes, JsVul, GitHub Advisory Database, Semgrep alerts)"
        ),
        "sklearn_version": sklearn.__version__,
        "dataset_sha256": file_sha256(dataset),
        "splits_sha256": file_sha256(splits),
        "real_code_sha256": file_sha256(real_code),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "seed": seed,
        "excluded_categories": EXCLUDED_CATEGORIES,
        "category_status": {"owasp": owasp_status, "api": api_status},
    }
    joblib.dump(bundle, output / "vulnminer.joblib", compress=3)
    (reports / "assessment.json").write_text(
        json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Exportar tabla comparativa completa de hiperparámetros y algoritmos.
    comp_rows = []
    for trial in binary_trials:
        m = trial["metrics"]
        comp_rows.append(
            {
                "task": "binary",
                "algorithm": trial["algorithm"],
                "hyperparameters": json.dumps(trial["hyperparameters"], sort_keys=True),
                "threshold": trial["threshold"],
                "val_accuracy": round(m["accuracy"], 4),
                "val_precision_macro": round(m["precision_macro"], 4),
                "val_recall_macro": round(m["recall_macro"], 4),
                "val_f1_macro": round(m["f1_macro"], 4),
                "val_secondary_metric": round(m["recall_vulnerable"], 4),
                "val_real_fix_pairs": m["real_code"]["fix_pairs"]["accuracy"],
                "val_real_alerts_auc": m["real_code"]["semgrep_alerts"]["auc"],
                "val_selection_score": round(m["selection_score"], 4),
                "selected": trial is chosen_binary,
            }
        )
    for trial, winner in (
        *[(t, chosen_owasp) for t in owasp_trials],
        *[(t, chosen_api) for t in api_trials],
    ):
        m = trial["metrics"]
        comp_rows.append(
            {
                "task": trial["task"],
                "algorithm": trial["algorithm"],
                "hyperparameters": json.dumps(trial["hyperparameters"], sort_keys=True),
                "threshold": trial["threshold"],
                "val_accuracy": round(m["exact_match"], 4),
                "val_precision_macro": round(m["precision_micro"], 4),
                "val_recall_macro": round(m["recall_micro"], 4),
                "val_f1_macro": round(m["f1_macro_active"], 4),
                "val_secondary_metric": round(m["f1_micro"], 4),
                "selected": trial is winner,
            }
        )
    pd.DataFrame(comp_rows).to_csv(
        reports / "model_comparison.csv", index=False, encoding="utf-8"
    )

    errors = public_test[
        ["source_id", "provenance", "language", "framework", "code", "label", "cwe"]
    ].copy()
    errors["prediction"] = binary_pred
    errors["probability_vulnerable"] = vulnerable_prob
    errors["error_type"] = np.where(
        (errors.label == "safe") & (errors.prediction == "vulnerable"),
        "false_positive",
        np.where(
            (errors.label == "vulnerable") & (errors.prediction == "safe"),
            "false_negative",
            "",
        ),
    )
    errors[errors.error_type.ne("")].to_csv(
        reports / "classification_errors.csv", index=False, encoding="utf-8"
    )

    metric_rows = []
    for standard, catalog, status_map, per_cat in (
        ("OWASP Top 10:2025", OWASP_2025, owasp_status, owasp_eval["per_category"]),
        ("OWASP API Security Top 10:2023", API_2023, api_status, api_eval["per_category"]),
    ):
        for code, name in catalog.items():
            info = status_map[code]
            scores = per_cat.get(code, {})
            metric_rows.append(
                {
                    "standard": standard,
                    "category": code,
                    "name": name,
                    "status": info["status"],
                    "train_public_support": info["train_public_support"],
                    "test_public_support": info["test_public_support"],
                    "precision": round(scores["precision"], 4) if scores else "",
                    "recall": round(scores["recall"], 4) if scores else "",
                    "f1": round(scores["f1-score"], 4) if scores else "",
                }
            )
    pd.DataFrame(metric_rows).to_csv(
        reports / "owasp_metrics.csv", index=False, encoding="utf-8"
    )
    print(json.dumps(metrics, indent=2, ensure_ascii=False))
    return metrics


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Entrena, evalúa y serializa los modelos de VULNMINER"
    )
    parser.add_argument("--dataset", type=Path, default=ROOT / "data/vulnerabilities.csv")
    parser.add_argument("--models", type=Path, default=ROOT / "models")
    parser.add_argument("--reports", type=Path, default=ROOT / "reports")
    parser.add_argument("--splits", type=Path, default=ROOT / "data/splits.csv")
    parser.add_argument("--real-code", type=Path, default=ROOT / "data/real_code.csv")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--jobs", type=int, default=1, help="Ajustes en paralelo")
    args = parser.parse_args()
    train(
        args.dataset, args.models, args.reports, args.splits, args.real_code, args.seed, args.jobs
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
