"""Ablación: modelo frente a la línea base de señales y frente a sí mismo sin un ingrediente."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import MultiLabelBinarizer

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]
from real_code_metrics import evaluate_real_code
from train import build_binary_estimator, learning_rows, vulnerable_scores
from vulnminer.catalog import API_CWE, API_2023, OWASP_2025, OWASP_CWE
from vulnminer.dataset import load_real_code
from vulnminer.features import make_text_vectorizer, make_vectorizer
from vulnminer.scanner import evidences_for
from vulnminer.splitting import load_or_create_splits, split_frames


def tags(value: object) -> list[str]:
    return [tag.strip() for tag in str(value).split(";") if tag.strip()]


def binary_metrics(y_true, y_pred) -> dict[str, float]:
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision_macro": float(
            precision_score(y_true, y_pred, average="macro", zero_division=0)
        ),
        "recall_macro": float(recall_score(y_true, y_pred, average="macro", zero_division=0)),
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
    }


def multi_metrics(y_true: np.ndarray, y_pred: np.ndarray, classes: list[str]) -> dict:
    active = np.where(y_true.sum(axis=0) > 0)[0]
    per_category = {}
    for index in active:
        code = classes[index]
        per_category[code] = {
            "precision": float(precision_score(y_true[:, index], y_pred[:, index], zero_division=0)),
            "recall": float(recall_score(y_true[:, index], y_pred[:, index], zero_division=0)),
            "f1": float(f1_score(y_true[:, index], y_pred[:, index], zero_division=0)),
            "support": int(y_true[:, index].sum()),
        }
    return {
        "precision_micro": float(precision_score(y_true, y_pred, average="micro", zero_division=0)),
        "recall_micro": float(recall_score(y_true, y_pred, average="micro", zero_division=0)),
        "f1_micro": float(f1_score(y_true, y_pred, average="micro", zero_division=0)),
        "f1_macro_active": float(
            f1_score(y_true[:, active], y_pred[:, active], average="macro", zero_division=0)
        ),
        "exact_match": float((y_true == y_pred).all(axis=1).mean()),
        "per_category": per_category,
    }


def signal_categories(code: str, mapping: dict[int, tuple[str, ...]], classes: set[str]) -> list[str]:
    categories: list[str] = []
    for _, _, cwe in evidences_for(code):
        if cwe is None:
            continue
        for category in mapping.get(int(cwe), ()):  # type: ignore[arg-type]
            if category in classes and category not in categories:
                categories.append(category)
    return categories


def model_categories(
    probabilities: np.ndarray, classes: list[str], threshold: float
) -> list[str]:
    return [code for code, probability in zip(classes, probabilities) if float(probability) >= threshold]


def _delta(model_value: float, baseline_value: float) -> float:
    return round(float(model_value) - float(baseline_value), 4)


def _markdown_table(rows: list[list[object]], headers: list[str]) -> str:
    def cell(value: object) -> str:
        return str(value).replace("|", "\\|").replace("\n", " ")

    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    lines.extend("| " + " | ".join(cell(value) for value in row) + " |" for row in rows)
    return "\n".join(lines)


def ingredients_table(results: dict[str, dict]) -> str:
    names = {
        "full_model": "Modelo completo",
        "without_signal_features": "Sin señales estáticas",
        "without_real_code": "Sin código real",
    }
    rows = [
        [
            names[name],
            f"{result['f1_macro']:.4f}",
            f"{result['real_code']['fix_pairs']['accuracy']:.4f}",
            f"{result['real_code']['semgrep_alerts']['auc']:.4f}",
        ]
        for name, result in results.items()
    ]
    return _markdown_table(
        rows,
        ["Variante", "F1 macro (prueba curada)", "Pares de arreglos reales", "AUC en alertas reales"],
    )


def _ingredients_section(results: dict[str, dict]) -> list[str]:
    if not results:
        return []
    return [
        "## Qué aporta cada ingrediente\n",
        "Mismo algoritmo e hiperparámetros, reentrenado sin un ingrediente cada vez. En código "
        "real, 0,5 equivale al azar.\n",
        ingredients_table(results) + "\n",
    ]


def _evaluate_variant(model, test: pd.DataFrame, real_test: pd.DataFrame) -> dict:
    return {
        **binary_metrics(test["label"].astype(str), model.predict(test["code"].astype(str))),
        "real_code": evaluate_real_code(real_test, vulnerable_scores(model, real_test["code"])),
    }


def ablate_ingredients(
    bundle: dict, curated: pd.DataFrame, real: pd.DataFrame, test: pd.DataFrame
) -> dict[str, dict]:
    """Repite el entrenamiento final quitando un solo ingrediente cada vez."""
    real_learned, real_test = (
        real[mask].reset_index(drop=True) for mask in (real["split"] != "test", real["split"] == "test")
    )
    variants = {
        "without_signal_features": (make_text_vectorizer(), learning_rows(curated, real_learned)),
        "without_real_code": (make_vectorizer(), learning_rows(curated, real_learned.iloc[:0])),
    }
    results = {"full_model": _evaluate_variant(bundle["binary_model"], test, real_test)}
    for name, (features, rows) in variants.items():
        classifier = build_binary_estimator(
            bundle["selected_binary_model"], bundle["selected_binary_hyperparameters"]
        )
        model = Pipeline([("features", features), ("classifier", classifier)])
        model.fit(rows["code"], rows["label"], classifier__sample_weight=rows["weight"])
        results[name] = _evaluate_variant(model, test, real_test)
    return results


def run(
    dataset_path: Path = ROOT / "data/vulnerabilities.csv",
    splits_path: Path = ROOT / "data/splits.csv",
    model_path: Path = ROOT / "models/vulnminer.joblib",
    reports: Path = ROOT / "reports",
    real_code_path: Path = ROOT / "data/real_code.csv",
    seed: int = 42,
    retrain: bool = False,
) -> dict[str, object]:
    bundle = joblib.load(model_path)
    data = pd.read_csv(dataset_path).fillna("")
    manifest = load_or_create_splits(data, splits_path, seed=seed)
    train_frame, validation_frame, test_frame = split_frames(data, manifest)
    vulnerable = test_frame[test_frame["label"] == "vulnerable"].reset_index(drop=True)

    binary_model = bundle["binary_model"]
    model_binary = binary_model.predict(test_frame["code"].astype(str))
    signal_binary = [
        "vulnerable" if evidences_for(str(code)) else "safe"
        for code in test_frame["code"]
    ]
    binary = {
        "model": binary_metrics(test_frame["label"].astype(str), model_binary),
        "signal_baseline": binary_metrics(test_frame["label"].astype(str), signal_binary),
    }
    binary["delta_f1_macro"] = _delta(binary["model"]["f1_macro"], binary["signal_baseline"]["f1_macro"])
    binary["delta_recall_vulnerable"] = _delta(
        binary["model"]["recall_vulnerable"], binary["signal_baseline"]["recall_vulnerable"]
    )

    ablation: dict[str, object] = {
        "test_records": int(len(test_frame)),
        "test_vulnerable_records": int(len(vulnerable)),
        "binary": binary,
    }

    for prefix, standard, mapping, catalog in (
        ("owasp", "OWASP Top 10:2025", OWASP_CWE, OWASP_2025),
        ("api", "OWASP API Security 2023", API_CWE, API_2023),
    ):
        classes = list(bundle.get(f"{prefix}_classes") or bundle.get(f"evaluated_{prefix}"))
        threshold = float(bundle.get(f"{prefix}_threshold", bundle.get("category_threshold", 0.4)))
        model = bundle.get(f"{prefix}_model")
        if model is None or not classes:
            continue
        probabilities = model.predict_proba(vulnerable["code"].astype(str))
        model_lists = [
            model_categories(row, classes, threshold) for row in probabilities
        ]
        baseline_lists = [
            signal_categories(str(code), mapping, set(classes))
            for code in vulnerable["code"]
        ]
        binarizer = MultiLabelBinarizer(classes=classes).fit([[]])
        column = f"{prefix}_categories"
        true = binarizer.transform(
            [[tag for tag in tags(value) if tag in classes] for value in vulnerable[column]]
        )
        model_matrix = binarizer.transform(model_lists)
        baseline_matrix = binarizer.transform(baseline_lists)
        entry = {
            "standard": standard,
            "classes": classes,
            "threshold": threshold,
            "model": multi_metrics(true, model_matrix, classes),
            "signal_baseline": multi_metrics(true, baseline_matrix, classes),
        }
        entry["delta_f1_micro"] = _delta(
            entry["model"]["f1_micro"], entry["signal_baseline"]["f1_micro"]
        )
        entry["delta_f1_macro_active"] = _delta(
            entry["model"]["f1_macro_active"],
            entry["signal_baseline"]["f1_macro_active"],
        )
        ablation[prefix] = entry

    if retrain:
        ablation["ingredients"] = ablate_ingredients(
            bundle,
            pd.concat([train_frame, validation_frame], ignore_index=True),
            load_real_code(real_code_path),
            test_frame,
        )

    reports.mkdir(parents=True, exist_ok=True)
    (reports / "ablation.json").write_text(
        json.dumps(ablation, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    rows = [
        ["Binario", "Modelo", binary["model"]["f1_macro"], binary["model"]["recall_vulnerable"]],
        ["Binario", "Señales estáticas", binary["signal_baseline"]["f1_macro"], binary["signal_baseline"]["recall_vulnerable"]],
    ]
    for key, name in (("owasp", "OWASP 2025"), ("api", "API 2023")):
        if key in ablation:
            entry = ablation[key]
            rows.append([name, "Modelo", entry["model"]["f1_micro"], entry["model"]["f1_macro_active"]])
            rows.append([name, "Señales estáticas", entry["signal_baseline"]["f1_micro"], entry["signal_baseline"]["f1_macro_active"]])
    pd.DataFrame(rows, columns=["Tarea", "Método", "F1 micro", "F1 macro"]).to_csv(
        reports / "ablation.csv", index=False, encoding="utf-8"
    )

    markdown_rows = [
        ["Binario", "Modelo", f"{binary['model']['f1_macro']:.4f}", f"{binary['model']['recall_vulnerable']:.4f}"],
        ["Binario", "Señales", f"{binary['signal_baseline']['f1_macro']:.4f}", f"{binary['signal_baseline']['recall_vulnerable']:.4f}"],
    ]
    for key, name in (("owasp", "OWASP 2025"), ("api", "API 2023")):
        if key in ablation:
            entry = ablation[key]
            markdown_rows.append([name, "Modelo", f"{entry['model']['f1_micro']:.4f}", f"{entry['model']['f1_macro_active']:.4f}"])
            markdown_rows.append([name, "Señales", f"{entry['signal_baseline']['f1_micro']:.4f}", f"{entry['signal_baseline']['f1_macro_active']:.4f}"])
    markdown = "\n".join(
        [
            "# Ablación: modelo frente a señales estáticas\n",
            "Línea base: presencia de señales estáticas sobre el mismo fragmento, con las "
            "categorías derivadas de la tabla CWE–OWASP. El modelo usa la misma partición de "
            "prueba persistida; las métricas multietiqueta se calculan sobre filas vulnerables.\n",
            _markdown_table(markdown_rows, ["Tarea", "Método", "F1 micro / macro", "Recall / macro activo"]),
            "\n## Interpretación\n",
            f"En binario, el modelo aporta {binary['delta_f1_macro']:+.4f} de F1 macro y "
            f"{binary['delta_recall_vulnerable']:+.4f} de recall vulnerable frente a la línea base. "
            "En multietiqueta, la comparación debe leerse por categoría: las señales aciertan las "
            "categorías mapeadas desde el CWE, mientras que el modelo puede recuperar patrones que "
            "la tabla no cubre y cometer errores propios. Un delta positivo no demuestra por sí solo "
            "generalización; por eso se complementa con la validación externa.\n",
            *_ingredients_section(ablation.get("ingredients", {})),
            "Los valores completos y las métricas por categoría están en `reports/ablation.json`.\n",
        ]
    )
    (reports / "ablation.md").write_text(markdown, encoding="utf-8")
    return ablation


def main() -> int:
    parser = argparse.ArgumentParser(description="Ablación modelo vs reglas")
    parser.add_argument("--dataset", type=Path, default=ROOT / "data/vulnerabilities.csv")
    parser.add_argument("--splits", type=Path, default=ROOT / "data/splits.csv")
    parser.add_argument("--model", type=Path, default=ROOT / "models/vulnminer.joblib")
    parser.add_argument("--reports", type=Path, default=ROOT / "reports")
    parser.add_argument("--real-code", type=Path, default=ROOT / "data/real_code.csv")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--retrain", action="store_true", help="Reentrena sin señales estáticas y sin código real"
    )
    args = parser.parse_args()
    report = run(
        args.dataset,
        args.splits,
        args.model,
        args.reports,
        args.real_code,
        args.seed,
        args.retrain,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
