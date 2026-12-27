"""Añade código real de proyectos open source como ejemplos seguros de entrenamiento.

El corpus etiquetado son fragmentos cortos escritos para mostrar una vulnerabilidad o su
arreglo. Sin código de aplicación corriente, el modelo confunde archivos normales con
vulnerables. Estas filas cubren ese hueco. Su etiqueta es un supuesto (nadie las auditó),
así que solo se usan en entrenamiento, nunca en validación ni en prueba, y se descarta
cualquier archivo con una señal de riesgo.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from vulnminer.dataset import canonical_code, clean_dataset, load_dataset
from vulnminer.rules import rule_matches
from vulnminer.scanner import evidences_for, language
from vulnminer.splitting import (
    SAFE_PROJECTS_PROVENANCE,
    build_split_manifest,
    validate_splits,
    write_split_manifest,
)

EXTENSIONS = {".py", ".java", ".js", ".ts", ".tsx"}
SKIP_PARTS = {"test", "tests", "e2e", "node_modules", "dist", "build", "alembic"}
SKIP_NAME_RE = re.compile(r"(\.d\.ts|\.gen\.ts|\.(spec|test|e2e-spec)\.[jt]sx?|Tests?\.java)$")
HEADER_RE = re.compile(r"\A\s*/\*.*?\*/\s*", re.DOTALL)
WINDOW = 60
MIN_LINES = 5


def _digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def project_rows(name: str, root: Path, limit: int, per_directory: int) -> list[dict]:
    """Muestra determinista de ventanas de código, sin concentrarse en una sola carpeta."""
    rows: list[dict] = []
    directories: Counter[Path] = Counter()
    files = [path for path in root.rglob("*") if path.is_file() and path.suffix in EXTENSIONS]
    for path in sorted(files, key=lambda item: _digest(item.relative_to(root).as_posix())):
        relative = path.relative_to(root)
        if len(rows) >= limit:
            break
        if (
            SKIP_PARTS & {part.lower() for part in relative.parts}
            or SKIP_NAME_RE.search(path.name)
            or directories[relative.parent] >= per_directory
        ):
            continue
        # La cabecera de licencia identificaría al proyecto, no a un código seguro.
        code = HEADER_RE.sub("", path.read_text(encoding="utf-8", errors="replace"))
        if evidences_for(code, path) or rule_matches(code):
            continue
        lines = canonical_code(code).split("\n")
        added = False
        for start in range(0, len(lines), WINDOW):
            chunk = canonical_code("\n".join(lines[start : start + WINDOW]))
            if chunk.count("\n") + 1 < MIN_LINES or len(rows) >= limit:
                continue
            source = f"{name}:{relative.as_posix()}:L{start + 1}"
            rows.append(
                {
                    "record_id": _digest(source)[:16],
                    "code": chunk,
                    "language": language(path),
                    "framework": "",
                    "label": "safe",
                    "cwe": 0,
                    "owasp_categories": "",
                    "api_categories": "",
                    "provenance": SAFE_PROJECTS_PROVENANCE,
                    "source_id": source,
                    "split_group": f"{name}:{relative.as_posix()}",
                    "synthetic": False,
                }
            )
            added = True
        directories[relative.parent] += added
    return rows


def run(
    dataset: Path,
    projects: list[tuple[str, str, Path]],
    output: Path,
    splits: Path,
    report_path: Path,
    limit: int,
    per_directory: int,
) -> dict:
    existing = load_dataset(dataset)
    # Volver a ejecutar el script reemplaza sus filas en lugar de acumularlas.
    existing = existing[existing["provenance"] != SAFE_PROJECTS_PROVENANCE]
    added: list[dict] = []
    detail = []
    for name, commit, root in projects:
        rows = project_rows(name, root, limit, per_directory)
        added.extend(rows)
        detail.append({"project": name, "commit": commit, "records": len(rows)})
    combined = pd.concat(
        [existing, pd.DataFrame(added)[list(existing.columns)]], ignore_index=True
    )
    cleaned, _ = clean_dataset(combined)
    cleaned.to_csv(output, index=False, encoding="utf-8")
    manifest = build_split_manifest(cleaned)
    write_split_manifest(manifest, splits)
    kept = cleaned[cleaned["provenance"] == SAFE_PROJECTS_PROVENANCE]
    report = {
        "projects": detail,
        "added_records": int(len(kept)),
        "added_by_language": {
            str(k): int(v) for k, v in kept["language"].value_counts().items()
        },
        "output_records": int(len(cleaned)),
        "splits": validate_splits(cleaned, manifest),
    }
    report_path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return report


def _project(value: str) -> tuple[str, str, Path]:
    try:
        name, commit, path = value.split("=", 2)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("use nombre=commit=ruta") from exc
    return name, commit, Path(path)


def main() -> int:
    parser = argparse.ArgumentParser(description="Añade código open source como ejemplos seguros")
    parser.add_argument("--project", type=_project, action="append", required=True)
    parser.add_argument("--dataset", type=Path, default=ROOT / "data/vulnerabilities.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "data/vulnerabilities.csv")
    parser.add_argument("--splits", type=Path, default=ROOT / "data/splits.csv")
    parser.add_argument("--report", type=Path, default=ROOT / "reports/safe_projects_report.json")
    parser.add_argument("--limit", type=int, default=200, help="Ventanas por proyecto")
    parser.add_argument("--per-directory", type=int, default=4, help="Archivos por carpeta")
    args = parser.parse_args()
    report = run(
        args.dataset, args.project, args.output, args.splits, args.report,
        args.limit, args.per_directory,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
