"""Ejecuta la CLI sobre un proyecto externo y registra la evidencia de validación."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from vulnminer.scanner import scan, write_reports


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _load_review(path: Path | None) -> dict[str, dict[str, str]]:
    if path is None or not path.is_file():
        return {}
    frame = pd.read_csv(path).fillna("")
    if "finding_id" not in frame.columns or "verdict" not in frame.columns:
        raise SystemExit("El CSV de revisión debe tener finding_id y verdict")
    return {
        str(row["finding_id"]): {
            "verdict": str(row["verdict"]).strip().lower(),
            "notes": str(row.get("notes", "")),
        }
        for _, row in frame.iterrows()
    }


def run(
    project: Path,
    model: Path,
    name: str,
    commit: str,
    reports: Path,
    output: Path,
    review_csv: Path | None = None,
) -> dict:
    project = project.resolve()
    output_dir = reports / "external_validation" / name
    report = scan(project, model, {"owasp2025", "api2023"}, output_dir)
    # Los reportes se publican: sin la ruta local de quien los generó.
    report["project_root"] = project.name
    write_reports(report, output_dir, {"json", "html"})
    review = _load_review(review_csv)
    details = []
    for finding in report["findings"]:
        verdict = review.get(finding["id"], {})
        details.append(
            {
                "id": finding["id"],
                "microservice": finding["microservice"],
                "file": finding["file"],
                "line": finding["line"],
                "problem": finding["problem"],
                "cwe": finding.get("cwe"),
                "owasp": [item["code"] for item in finding["owasp_top10_2025"]],
                "api": [item["code"] for item in finding["owasp_api_2023"]],
                "confidence": finding["confidence"],
                "severity": finding["severity_estimate"],
                "status": finding["status"],
                "verdict": verdict.get("verdict", "pendiente"),
                "review_notes": verdict.get("notes", ""),
            }
        )
    counts = {
        "true_positives": sum(1 for item in details if item["verdict"] == "tp"),
        "false_positives": sum(1 for item in details if item["verdict"] == "fp"),
        "uncertain": sum(1 for item in details if item["verdict"] not in {"tp", "fp"}),
    }
    model_metadata = report.get("model_metadata", {})
    payload = {
        "project": name,
        "path": project.name,
        "commit": commit,
        "model_sha256": _sha256(Path(model)),
        "model_generated_at": model_metadata.get("generated_at"),
        "model_dataset_sha256": model_metadata.get("dataset_sha256"),
        "command": (
            f"vulnminer scan {project.name} --standards owasp2025,api2023 "
            f"--format json,html --output ./reportes"
        ),
        "files_analyzed": report["summary"]["files_analyzed"],
        "findings": report["summary"]["potential_findings"],
        "microservices": report["summary"]["microservices"],
        "categories_demonstrated": report["summary"]["categories_demonstrated"],
        "true_positives": counts["true_positives"],
        "false_positives": counts["false_positives"],
        "uncertain": counts["uncertain"],
        "notes": (
            "Revisión manual registrada en el CSV de revisión."
            if review
            else "Revisión manual pendiente: complete verdict con tp/fp/uncertain."
        ),
        "details": details,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Validación funcional sobre un proyecto externo")
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--model", type=Path, default=ROOT / "models/vulnminer.joblib")
    parser.add_argument("--name", default="externo")
    parser.add_argument("--commit", default="desconocido")
    parser.add_argument("--reports", type=Path, default=ROOT / "reports")
    parser.add_argument("--output", type=Path, default=ROOT / "reports/external_validation.json")
    parser.add_argument("--review-csv", type=Path, default=None)
    args = parser.parse_args()
    payload = run(
        args.project,
        args.model,
        args.name,
        args.commit,
        args.reports,
        args.output,
        args.review_csv,
    )
    print(
        json.dumps(
            {key: payload[key] for key in ("project", "files_analyzed", "findings", "true_positives", "false_positives", "uncertain")},
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
