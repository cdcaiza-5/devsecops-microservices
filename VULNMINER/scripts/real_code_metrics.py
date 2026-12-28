"""Métricas sobre código de proyectos reales (`data/real_code.csv`)."""
from __future__ import annotations

from collections.abc import Callable

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

SEMGREP_ALERTS = "Alertas Semgrep etiquetadas"
OWN_ALERTS = "Alertas propias"
ALERT_PROVENANCES = (SEMGREP_ALERTS, OWN_ALERTS)


def fix_pairs(rows: pd.DataFrame, scores: np.ndarray) -> pd.DataFrame:
    """Una fila por arreglo: si el modelo puntúa más lo vulnerable y cuánto creció el código."""
    size = rows["code"].str.replace(r"\s+", "", regex=True).str.len()
    table = rows[["pair_id", "label", "project"]].assign(score=scores, size=size)
    sides = {
        label: table[(table["pair_id"] != "") & (table["label"] == label)].set_index("pair_id")
        for label in ("vulnerable", "safe")
    }
    vulnerable, fixed = sides["vulnerable"], sides["safe"].loc[sides["vulnerable"].index]
    gap = vulnerable["score"] - fixed["score"]
    return pd.DataFrame(
        {
            "project": vulnerable["project"],
            "win": (gap > 0) + (gap == 0) / 2,
            "growth": np.sign(fixed["size"] - vulnerable["size"]),
        }
    ).reset_index(drop=True)


def pair_accuracy(pairs: pd.DataFrame, weights: np.ndarray | None = None) -> float:
    """Arreglos bien ordenados, promediando los que alargan el código y los que lo acortan.

    Casi todos los arreglos añaden código. Sin ese promedio, un modelo que solo mirara el tamaño
    pasaría del 50 %.
    """
    weights = np.ones(len(pairs)) if weights is None else weights
    return float(
        np.mean(
            [
                np.average(pairs["win"][mask], weights=weights[mask])
                for mask in (pairs["growth"].to_numpy() > 0, pairs["growth"].to_numpy() < 0)
            ]
        )
    )


def project_interval(
    metric: Callable[[np.ndarray], float], projects: pd.Series, iterations: int = 400
) -> list[float]:
    """Intervalo percentil 95 % remuestreando proyectos enteros, no filas."""
    codes, names = pd.factorize(projects)
    rng = np.random.default_rng(42)
    values = [
        metric(np.bincount(rng.integers(0, len(names), len(names)), minlength=len(names))[codes])
        for _ in range(iterations)
    ]
    return [round(float(value), 4) for value in np.percentile(values, [2.5, 97.5])]


def evaluate_real_code(rows: pd.DataFrame, scores: np.ndarray, intervals: bool = True) -> dict:
    pairs = fix_pairs(rows, scores)
    result = {
        "fix_pairs": {
            "pairs": len(pairs),
            "projects": int(pairs["project"].nunique()),
            "accuracy": round(pair_accuracy(pairs), 4),
        }
    }
    if intervals:
        result["fix_pairs"]["ci95"] = project_interval(
            lambda weights: pair_accuracy(pairs, weights), pairs["project"]
        )
    for key, provenance in (("semgrep_alerts", SEMGREP_ALERTS), ("own_alerts", OWN_ALERTS)):
        mask = (rows["provenance"] == provenance).to_numpy()
        real, ranked = (rows["label"][mask] == "vulnerable").to_numpy(), scores[mask]
        result[key] = {
            "real": int(real.sum()),
            "false": int((~real).sum()),
            "projects": int(rows["project"][mask].nunique()),
            "auc": round(float(roc_auc_score(real, ranked)), 4),
        }
        if intervals:
            result[key]["ci95"] = project_interval(
                lambda weights, real=real, ranked=ranked: roc_auc_score(
                    real, ranked, sample_weight=weights
                ),
                rows["project"][mask],
            )
    return result
