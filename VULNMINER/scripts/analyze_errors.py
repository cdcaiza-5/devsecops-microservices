"""SEMMA Assess: análisis de falsos positivos y falsos negativos."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES_PER_TYPE = 4


def _markdown_table(rows: list[list[object]], headers: list[str]) -> str:
    def cell(value: object) -> str:
        return str(value).replace("|", "\\|").replace("\n", " ")

    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    lines.extend("| " + " | ".join(cell(value) for value in row) + " |" for row in rows)
    return "\n".join(lines)


def _excerpt(code: str, limit: int = 5) -> str:
    lines = str(code).splitlines()[:limit]
    text = "\n".join(lines)
    return text + ("\n..." if len(str(code).splitlines()) > limit else "")


def _examples(errors: pd.DataFrame, error_type: str) -> list[dict[str, object]]:
    subset = errors[errors["error_type"] == error_type].sort_values(
        "probability_vulnerable", ascending=(error_type == "false_positive")
    )
    examples = []
    for _, row in subset.head(EXAMPLES_PER_TYPE).iterrows():
        examples.append(
            {
                "source_id": str(row["source_id"]),
                "language": str(row["language"]),
                "provenance": str(row["provenance"]),
                "cwe": f"CWE-{row['cwe']}" if str(row["cwe"]).strip() else None,
                "prediction": str(row["prediction"]),
                "probability_vulnerable": round(float(row["probability_vulnerable"]), 4),
                "code": _excerpt(row["code"]),
            }
        )
    return examples


def _provenance_gap(by_provenance: dict[str, dict]) -> str:
    supported = {name: entry for name, entry in by_provenance.items() if entry["support"] >= 30}
    ordered = sorted(supported, key=lambda name: supported[name]["f1_macro"])
    worst, best = ordered[0], ordered[-1]
    return (
        f"El F1 macro va de {supported[worst]['f1_macro']:.2f} en {worst} a "
        f"{supported[best]['f1_macro']:.2f} en {best}."
    )


def analyze(
    assessment_path: Path = ROOT / "reports/assessment.json",
    errors_path: Path = ROOT / "reports/classification_errors.csv",
    output_json: Path = ROOT / "reports/error_analysis.json",
    output_md: Path = ROOT / "reports/error_analysis.md",
    output_csv: Path = ROOT / "reports/error_summary.csv",
) -> dict[str, object]:
    assessment = json.loads(assessment_path.read_text(encoding="utf-8"))
    errors = pd.read_csv(errors_path).fillna("")
    if "error_type" not in errors.columns:
        raise ValueError("classification_errors.csv no contiene error_type")

    errors = errors[errors["error_type"].isin({"false_positive", "false_negative"})]
    counts = errors["error_type"].value_counts().to_dict()
    total_errors = int(len(errors))
    test = assessment["binary_test"]
    summary = {
        "test_records": int(assessment["test_public_records"]),
        "accuracy": test["accuracy"],
        "precision_macro": test["precision_macro"],
        "recall_macro": test["recall_macro"],
        "f1_macro": test["f1_macro"],
        "recall_vulnerable": test["recall_vulnerable"],
        "total_errors": total_errors,
        "false_positives": int(counts.get("false_positive", 0)),
        "false_negatives": int(counts.get("false_negative", 0)),
        "error_rate": round(total_errors / max(1, int(assessment["test_public_records"])), 4),
    }

    rows: list[dict[str, object]] = []
    by_language: dict[str, dict[str, object]] = {}
    for language, metrics in assessment["binary_test_by_language"].items():
        subset = errors[errors["language"] == language]
        entry = {
            "support": int(metrics["support"]),
            "f1_macro": metrics["f1_macro"],
            "false_positives": int((subset["error_type"] == "false_positive").sum()),
            "false_negatives": int((subset["error_type"] == "false_negative").sum()),
            "errors": int(len(subset)),
            "error_rate": round(len(subset) / max(1, int(metrics["support"])), 4),
        }
        by_language[language] = entry
        rows.append(["language", language, *entry.values()])

    by_provenance: dict[str, dict[str, object]] = {}
    for provenance, metrics in assessment["binary_test_by_provenance"].items():
        subset = errors[errors["provenance"] == provenance]
        entry = {
            "support": int(metrics["support"]),
            "f1_macro": metrics["f1_macro"],
            "false_positives": int((subset["error_type"] == "false_positive").sum()),
            "false_negatives": int((subset["error_type"] == "false_negative").sum()),
            "errors": int(len(subset)),
            "error_rate": round(len(subset) / max(1, int(metrics["support"])), 4),
        }
        by_provenance[provenance] = entry
        rows.append(["provenance", provenance, *entry.values()])

    cwe_counts = errors.groupby(["cwe", "error_type"]).size().reset_index(name="count")
    cwe_summary = (
        errors.groupby("cwe")
        .agg(errors=("error_type", "size"))
        .sort_values("errors", ascending=False)
        .head(10)
        .reset_index()
    )
    top_cwe = [
        {
            "cwe": f"CWE-{row['cwe']}",
            "errors": int(row["errors"]),
            "false_positives": int(
                cwe_counts[
                    (cwe_counts["cwe"] == row["cwe"])
                    & (cwe_counts["error_type"] == "false_positive")
                ]["count"].sum()
            ),
            "false_negatives": int(
                cwe_counts[
                    (cwe_counts["cwe"] == row["cwe"])
                    & (cwe_counts["error_type"] == "false_negative")
                ]["count"].sum()
            ),
        }
        for _, row in cwe_summary.iterrows()
    ]

    report = {
        "summary": summary,
        "by_language": by_language,
        "by_provenance": by_provenance,
        "top_cwe": top_cwe,
        "examples": {
            "false_positives": _examples(errors, "false_positive"),
            "false_negatives": _examples(errors, "false_negative"),
        },
        "interpretation": (
            "Los falsos negativos concentran el riesgo operativo (vulnerabilidades no "
            "reportadas); los falsos positivos afectan la confianza y deben revisarse. "
            f"{_provenance_gap(by_provenance)} El rendimiento depende de la familia de datos; "
            "por eso se mide también sobre código real y proyectos externos."
        ),
    }

    output_json.parent.mkdir(parents=True, exist_ok=True)
    output_json.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    pd.DataFrame(rows, columns=["dimension", "value", "support", "f1_macro", "false_positives", "false_negatives", "errors", "error_rate"]).to_csv(
        output_csv, index=False, encoding="utf-8"
    )

    summary_rows = [
        ["Registros de prueba", summary["test_records"]],
        ["Exactitud", f"{summary['accuracy']:.4f}"],
        ["F1 macro", f"{summary['f1_macro']:.4f}"],
        ["Recall vulnerable", f"{summary['recall_vulnerable']:.4f}"],
        ["Errores", summary["total_errors"]],
        ["Falsos positivos", summary["false_positives"]],
        ["Falsos negativos", summary["false_negatives"]],
        ["Tasa de error", f"{summary['error_rate']:.4f}"],
    ]
    language_rows = [
        [name, entry["support"], f"{entry['f1_macro']:.4f}", entry["false_positives"], entry["false_negatives"], f"{entry['error_rate']:.4f}"]
        for name, entry in sorted(by_language.items(), key=lambda item: item[1]["error_rate"], reverse=True)
    ]
    provenance_rows = [
        [name, entry["support"], f"{entry['f1_macro']:.4f}", entry["false_positives"], entry["false_negatives"], f"{entry['error_rate']:.4f}"]
        for name, entry in sorted(by_provenance.items(), key=lambda item: item[1]["error_rate"], reverse=True)
    ]
    example_sections = []
    for label, key in (("Falsos positivos", "false_positives"), ("Falsos negativos", "false_negatives")):
        parts = [f"### {label}\n"]
        if not report["examples"][key]:
            parts.append("No se registraron ejemplos en esta partición.\n")
        for example in report["examples"][key]:
            parts.append(
                f"**{example['source_id']}** · {example['language']} · "
                f"{example['cwe'] or 'sin CWE'} · probabilidad {example['probability_vulnerable']:.4f}\n\n"
                f"```\n{example['code']}\n```\n"
            )
        example_sections.append("\n".join(parts))

    markdown = "\n".join(
        [
            "# Análisis de errores (SEMMA Assess)\n",
            "Generado por `scripts/analyze_errors.py` a partir de `reports/assessment.json` "
            "y `reports/classification_errors.csv`.\n",
            "## Resumen\n",
            _markdown_table(summary_rows, ["Métrica", "Valor"]),
            "\n## Errores por lenguaje\n",
            _markdown_table(language_rows, ["Lenguaje", "Soporte", "F1 macro", "FP", "FN", "Tasa de error"]),
            "\n## Errores por procedencia\n",
            _markdown_table(provenance_rows, ["Procedencia", "Soporte", "F1 macro", "FP", "FN", "Tasa de error"]),
            "\n## CWE con más errores\n",
            _markdown_table(
                [[item["cwe"], item["errors"], item["false_positives"], item["false_negatives"]] for item in top_cwe],
                ["CWE", "Errores", "FP", "FN"],
            ),
            "\n## Ejemplos\n",
            *example_sections,
            "\n## Interpretación\n",
            report["interpretation"],
            "\nLos falsos positivos y negativos se calcularon sobre la partición de prueba "
            "persistida en `data/splits.csv`; no se usaron para seleccionar hiperparámetros.\n",
        ]
    )
    output_md.write_text(markdown, encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Analiza FP/FN del modelo")
    parser.add_argument("--assessment", type=Path, default=ROOT / "reports/assessment.json")
    parser.add_argument(
        "--errors", type=Path, default=ROOT / "reports/classification_errors.csv"
    )
    parser.add_argument("--json", type=Path, default=ROOT / "reports/error_analysis.json")
    parser.add_argument("--md", type=Path, default=ROOT / "reports/error_analysis.md")
    parser.add_argument("--csv", type=Path, default=ROOT / "reports/error_summary.csv")
    args = parser.parse_args()
    report = analyze(args.assessment, args.errors, args.json, args.md, args.csv)
    print(json.dumps(report["summary"], indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
