"""SEMMA Explore: estadísticas descriptivas, desbalance y visualizaciones."""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from vulnminer.catalog import API_2023, OWASP_2025
from vulnminer.splitting import is_train_only
from vulnminer.features import pattern_features

TOKEN_RE = re.compile(r"\w+")


def _counts(series: pd.Series, fill=0) -> dict[str, int]:
    values = series.astype(str).str.split(";").explode()
    values = values[values.ne("")]
    return {str(key): int(value) for key, value in values.value_counts().items()}


def _length_stats(subset: pd.DataFrame) -> dict[str, float]:
    if subset.empty:
        return {
            "mean_chars": 0.0,
            "median_chars": 0.0,
            "mean_lines": 0.0,
            "median_lines": 0.0,
            "mean_tokens": 0.0,
            "median_tokens": 0.0,
        }
    chars = subset["code"].astype(str).str.len()
    lines = subset["code"].astype(str).str.count("\n") + 1
    tokens = subset["code"].astype(str).map(lambda value: len(TOKEN_RE.findall(value)))
    return {
        "mean_chars": round(float(chars.mean()), 2),
        "median_chars": round(float(chars.median()), 2),
        "mean_lines": round(float(lines.mean()), 2),
        "median_lines": round(float(lines.median()), 2),
        "mean_tokens": round(float(tokens.mean()), 2),
        "median_tokens": round(float(tokens.median()), 2),
    }


def _descriptive_rows(data: pd.DataFrame) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []

    def add(scope: str, value: str, subset: pd.DataFrame) -> None:
        rows.append(
            {
                "scope": scope,
                "value": value,
                "records": int(len(subset)),
                "safe": int((subset["label"] == "safe").sum()),
                "vulnerable": int((subset["label"] == "vulnerable").sum()),
                **_length_stats(subset),
            }
        )

    add("global", "todos", data)
    for label in sorted(data["label"].unique()):
        add("label", str(label), data[data["label"] == label])
    for language in sorted(data["language"].unique()):
        add("language", str(language), data[data["language"] == language])
    for framework in sorted(value for value in data["framework"].unique() if value):
        add("framework", str(framework), data[data["framework"] == framework])
    for code, name in OWASP_2025.items():
        subset = data[
            data["label"].eq("vulnerable")
            & data["owasp_categories"].astype(str).str.split(";").apply(lambda tags: code in tags)
        ]
        add("owasp", f"{code} {name}", subset)
    for code, name in API_2023.items():
        subset = data[
            data["label"].eq("vulnerable")
            & data["api_categories"].astype(str).str.split(";").apply(lambda tags: code in tags)
        ]
        add("api", f"{code} {name}", subset)
    return rows


def _save_label_chart(data: pd.DataFrame, target: Path) -> None:
    labels = data["label"].value_counts()
    colors = ["#b45309" if label == "vulnerable" else "#2563eb" for label in labels.index]
    figure, axis = plt.subplots(figsize=(6.2, 4.2))
    bars = axis.bar(labels.index, labels.values, color=colors)
    total = int(labels.sum())
    for bar, value in zip(bars, labels.values):
        axis.text(
            bar.get_x() + bar.get_width() / 2,
            value + total * 0.01,
            f"{value} ({value / total:.1%})",
            ha="center",
            fontsize=9,
        )
    axis.set_ylabel("Registros")
    axis.set_ylim(0, max(labels.values) * 1.18)
    axis.set_title("Balance de clases")
    figure.tight_layout()
    figure.savefig(target, dpi=150)
    plt.close(figure)


def _save_language_chart(data: pd.DataFrame, target: Path) -> None:
    counts = data["language"].value_counts()
    figure, axis = plt.subplots(figsize=(7.5, 4.2))
    axis.bar(counts.index, counts.values, color="#0f766e")
    for position, value in enumerate(counts.values):
        axis.text(position, value + counts.max() * 0.01, str(value), ha="center", fontsize=9)
    axis.set_ylabel("Registros")
    axis.set_title("Distribución por lenguaje / tipo de archivo")
    figure.tight_layout()
    figure.savefig(target, dpi=150)
    plt.close(figure)


def _save_owasp_chart(public_owasp: dict[str, int], target: Path) -> None:
    codes = list(OWASP_2025)
    values = [int(public_owasp.get(code, 0)) for code in codes]
    figure, axis = plt.subplots(figsize=(9.0, 4.2))
    colors = ["#2563eb" if value else "#cbd5e1" for value in values]
    bars = axis.bar(codes, values, color=colors)
    for bar, value in zip(bars, values):
        axis.text(
            bar.get_x() + bar.get_width() / 2,
            value + max(values) * 0.02,
            str(value),
            ha="center",
            fontsize=8,
        )
    axis.set_ylabel("Casos vulnerables públicos")
    axis.set_title("Soporte público por categoría OWASP Top 10:2025")
    axis.tick_params(axis="x", rotation=35)
    figure.tight_layout()
    figure.savefig(target, dpi=150)
    plt.close(figure)


def _save_signal_chart(signal_counts: dict[str, int], target: Path) -> None:
    items = sorted(signal_counts.items(), key=lambda item: item[1], reverse=True)[:15]
    figure, axis = plt.subplots(figsize=(9.0, 5.2))
    codes = [name for name, _ in items][::-1]
    values = [value for _, value in items][::-1]
    axis.barh(codes, values, color="#7c3aed")
    for position, value in enumerate(values):
        axis.text(value + max(values) * 0.01, position, str(value), va="center", fontsize=8)
    axis.set_xlabel("Registros con la señal")
    axis.set_title("Frecuencia de señales estáticas (top 15)")
    figure.tight_layout()
    figure.savefig(target, dpi=150)
    plt.close(figure)


def _save_imbalance_chart(
    public_owasp: dict[str, int], public_api: dict[str, int], target: Path
) -> None:
    figure, axes = plt.subplots(1, 2, figsize=(12.5, 5.0))
    for axis, title, values in (
        (axes[0], "OWASP Top 10:2025", public_owasp),
        (axes[1], "OWASP API Security 2023", public_api),
    ):
        codes = list(values)
        support = [int(values[code]) for code in codes]
        order = np.argsort(support)
        codes = [codes[index] for index in order]
        support = [support[index] for index in order]
        axis.barh(codes, support, color="#b45309")
        axis.set_xscale("symlog")
        axis.set_xlabel("Casos vulnerables públicos (symlog)")
        axis.set_title(f"Desbalance por categoría — {title}")
        for position, value in enumerate(support):
            axis.text(max(value, 1) * 1.05, position, str(value), va="center", fontsize=7)
    figure.tight_layout()
    figure.savefig(target, dpi=150)
    plt.close(figure)


def _save_length_chart(data: pd.DataFrame, target: Path) -> None:
    figure, axes = plt.subplots(1, 2, figsize=(12.0, 4.4))
    for label, color in (("safe", "#2563eb"), ("vulnerable", "#b45309")):
        values = data.loc[data["label"] == label, "code"].astype(str).str.len()
        values = values[values > 0]
        axes[0].hist(
            np.log10(values),
            bins=40,
            alpha=0.55,
            label=label,
            color=color,
        )
    axes[0].set_xlabel("log10(caracteres)")
    axes[0].set_ylabel("Registros")
    axes[0].set_title("Longitud de los fragmentos")
    axes[0].legend()
    languages = sorted(data["language"].unique())
    groups = [
        data.loc[data["language"] == language, "code"].astype(str).str.len().values
        for language in languages
    ]
    axes[1].boxplot(groups, showfliers=False)
    axes[1].set_xticks(range(1, len(languages) + 1), languages)
    axes[1].set_ylabel("Caracteres")
    axes[1].set_title("Longitud por lenguaje")
    axes[1].tick_params(axis="x", rotation=20)
    figure.tight_layout()
    figure.savefig(target, dpi=150)
    plt.close(figure)


def _save_framework_chart(frameworks: dict[str, int], target: Path) -> None:
    items = sorted(frameworks.items(), key=lambda item: item[1], reverse=True)[:18]
    if not items:
        return
    figure, axis = plt.subplots(figsize=(9.0, 5.2))
    names = [name for name, _ in items][::-1]
    values = [value for _, value in items][::-1]
    axis.barh(names, values, color="#0891b2")
    axis.set_xlabel("Registros")
    axis.set_title("Cobertura por framework (top 18)")
    for position, value in enumerate(values):
        axis.text(value + max(values) * 0.01, position, str(value), va="center", fontsize=7)
    figure.tight_layout()
    figure.savefig(target, dpi=150)
    plt.close(figure)


def _save_split_chart(merged: pd.DataFrame, target: Path) -> None:
    table = merged.groupby(["split", "label"]).size().unstack(fill_value=0)
    table = table.reindex(["train", "val", "test"]).fillna(0)
    figure, axis = plt.subplots(figsize=(7.0, 4.2))
    bottom = np.zeros(len(table))
    for label, color in (("safe", "#2563eb"), ("vulnerable", "#b45309")):
        if label in table:
            values = table[label].values
            axis.bar(table.index, values, bottom=bottom, label=label, color=color)
            bottom += values
    axis.set_ylabel("Registros")
    axis.set_title("Distribución de la partición persistida")
    axis.legend()
    figure.tight_layout()
    figure.savefig(target, dpi=150)
    plt.close(figure)


def explore(
    dataset: Path = ROOT / "data/vulnerabilities.csv",
    reports: Path = ROOT / "reports",
    splits: Path = ROOT / "data/splits.csv",
) -> dict:
    data = pd.read_csv(dataset).fillna("")
    reports.mkdir(parents=True, exist_ok=True)
    synthetic_mask = data["synthetic"].astype(str).str.lower().isin(["true", "1"])
    teacher_mask = data["provenance"] == "Dataset profesor (muestra deduplicada)"
    public = data[~is_train_only(data)]
    public_vulnerable = public[public["label"] == "vulnerable"]

    public_owasp = _counts(public_vulnerable["owasp_categories"])
    public_api = _counts(public_vulnerable["api_categories"])
    all_owasp = _counts(data.loc[data["label"] == "vulnerable", "owasp_categories"])
    all_api = _counts(data.loc[data["label"] == "vulnerable", "api_categories"])
    framework_counts = {
        str(key): int(value)
        for key, value in data["framework"].value_counts().items()
        if str(key)
    }
    signal_flags = pattern_features(data["code"].astype(str).tolist())
    signal_counts = {
        name: int(sum(1 for flags in signal_flags if flags.get(name, 0.0)))
        for name in signal_flags[0]
        if name not in {"line_count", "has_http_endpoint"}
    }
    signal_counts["has_http_endpoint"] = int(
        sum(1 for flags in signal_flags if flags.get("has_http_endpoint", 0.0))
    )

    quality: dict[str, object] = {
        "duplicates_exact": int(data.duplicated(["code", "label", "cwe"]).sum()),
        "duplicates_code": int(data.duplicated("code").sum()),
        "label_conflict_groups": int(
            data.groupby("code")["label"].nunique().gt(1).sum()
        ),
        "cwe_conflict_groups": int(data.groupby("code")["cwe"].nunique().gt(1).sum()),
        "missing_code": int(data["code"].astype(str).str.strip().eq("").sum()),
        "missing_cwe": int(data["cwe"].astype(str).str.strip().eq("").sum()),
    }
    quality_path = reports / "dataset_quality.json"
    if quality_path.is_file():
        quality["cleanup"] = json.loads(quality_path.read_text(encoding="utf-8"))

    split_info: dict[str, object] = {}
    merged: pd.DataFrame | None = None
    if splits.is_file():
        manifest = pd.read_csv(splits, dtype=str)
        merged = data.merge(manifest, on="record_id", how="left", validate="one_to_one")
        split_info = {
            "counts": {str(k): int(v) for k, v in merged["split"].value_counts().items()},
            "by_label": {
                f"{split}|{label}": int(value)
                for (split, label), value in merged.groupby(["split", "label"]).size().items()
            },
            "by_language": {
                f"{split}|{language}": int(value)
                for (split, language), value in merged.groupby(["split", "language"]).size().items()
            },
        }

    labels = data["label"].value_counts()
    imbalance = {
        "counts": {str(key): int(value) for key, value in labels.items()},
        "proportions": {
            str(key): round(float(value) / len(data), 4) for key, value in labels.items()
        },
        "owasp_public_support": public_owasp,
        "api_public_support": public_api,
    }

    stats: dict[str, object] = {
        "records": int(len(data)),
        "public_records": int(len(public)),
        "teacher_records": int(teacher_mask.sum()),
        "synthetic_records": int(synthetic_mask.sum()),
        "train_only_records": int(is_train_only(data).sum()),
        "duplicates_exact": quality["duplicates_exact"],
        "duplicates_code": quality["duplicates_code"],
        "label_conflict_groups": quality["label_conflict_groups"],
        "cwe_conflict_groups": quality["cwe_conflict_groups"],
        "missing_code": quality["missing_code"],
        "missing_cwe": quality["missing_cwe"],
        "labels": {str(k): int(v) for k, v in labels.items()},
        "provenance": {str(k): int(v) for k, v in data["provenance"].value_counts().items()},
        "languages": {str(k): int(v) for k, v in data["language"].value_counts().items()},
        "frameworks": framework_counts,
        "public_owasp": public_owasp,
        "public_api": public_api,
        "all_owasp": all_owasp,
        "all_api": all_api,
        "signals": signal_counts,
        "imbalance": imbalance,
        "quality": quality,
        "splits": split_info,
        "code_length": {
            str(label): _length_stats(data[data["label"] == label])
            for label in sorted(data["label"].unique())
        },
    }

    descriptive = pd.DataFrame(_descriptive_rows(data))
    descriptive.to_csv(reports / "descriptive_stats.csv", index=False, encoding="utf-8")

    _save_label_chart(data, reports / "distribucion_etiquetas.png")
    _save_language_chart(data, reports / "distribucion_lenguajes.png")
    _save_framework_chart(framework_counts, reports / "distribucion_frameworks.png")
    _save_owasp_chart(public_owasp, reports / "distribucion_owasp.png")
    _save_signal_chart(signal_counts, reports / "frecuencia_senales.png")
    _save_imbalance_chart(public_owasp, public_api, reports / "desbalance_categorias.png")
    _save_length_chart(data, reports / "longitud_codigo.png")
    if merged is not None:
        _save_split_chart(merged, reports / "distribucion_particiones.png")
        (
            merged.groupby(["split", "label", "language"])
            .size()
            .rename("records")
            .reset_index()
            .to_csv(reports / "split_distribution.csv", index=False, encoding="utf-8")
        )
        (
            merged.groupby(["framework", "language", "split", "label"])
            .size()
            .rename("records")
            .reset_index()
            .to_csv(reports / "framework_distribution.csv", index=False, encoding="utf-8")
        )

    (reports / "exploration.json").write_text(
        json.dumps(stats, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Estadísticas y gráficos del dataset")
    parser.add_argument("--dataset", type=Path, default=ROOT / "data/vulnerabilities.csv")
    parser.add_argument("--reports", type=Path, default=ROOT / "reports")
    parser.add_argument("--splits", type=Path, default=ROOT / "data/splits.csv")
    args = parser.parse_args()
    summary = explore(args.dataset, args.reports, args.splits)
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
