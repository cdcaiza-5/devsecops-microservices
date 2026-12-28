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
from vulnminer.features import strip_comments
from vulnminer.rules import rule_matches
from vulnminer.scanner import evidences_for, language
from vulnminer.splitting import (
    SAFE_PROJECTS_PROVENANCE,
    build_split_manifest,
    validate_splits,
    write_split_manifest,
)

EXTENSIONS = {
    ".py", ".java", ".js", ".jsx", ".ts", ".tsx", ".php", ".rb", ".go", ".cs", ".kt",
}
SKIP_PARTS = {
    "test", "tests", "__tests__", "spec", "e2e", "node_modules", "dist", "build", "alembic",
}
SKIP_NAME_RE = re.compile(
    r"(\.d\.ts|\.gen\.ts|\.(spec|test|e2e-spec)\.[jt]sx?|Tests?\.(java|php|cs|kt)|_test\.(go|rb))$"
)
WINDOW = 60
MIN_LINES = 5
MIN_CHARS = 10
MAX_LINE_LENGTH = 400


def _digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _is_ordinary_code(chunk: str, whole_file: bool) -> bool:
    """Descarta código minificado y restos sueltos; un archivo diminuto entero sí cuenta."""
    lines = [line for line in chunk.split("\n") if line.strip()]
    if not lines or max(map(len, lines)) > MAX_LINE_LENGTH:
        return False
    return len(lines) >= MIN_LINES or (whole_file and len("".join(chunk.split())) >= MIN_CHARS)


def project_rows(
    name: str, root: Path, limit: int, per_directory: int, folders: tuple[str, ...] = ()
) -> list[dict]:
    """Muestra determinista de ventanas de código, sin concentrarse en una sola carpeta."""
    rows: list[dict] = []
    directories: Counter[Path] = Counter()
    files = [
        path
        for folder in folders or (".",)
        for path in (root / folder).rglob("*")
        if path.is_file() and path.suffix in EXTENSIONS
    ]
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
        code = strip_comments(path.read_text(encoding="utf-8", errors="replace"))
        if evidences_for(code, path) or rule_matches(code):
            continue
        lines = code.splitlines()
        added = False
        for start in range(0, len(lines), WINDOW):
            chunk = canonical_code("\n".join(lines[start : start + WINDOW]))
            if len(rows) >= limit or not _is_ordinary_code(chunk, len(lines) <= WINDOW):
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
    projects: Path,
    sources: Path,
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
    for project in pd.read_csv(projects).fillna("").itertuples():
        root = sources / project.project
        if not root.is_dir():
            raise SystemExit(f"Falta {root}: descargue {project.project} en {project.commit}")
        rows = project_rows(
            project.project, root, limit, per_directory, tuple(project.folders.split())
        )
        added.extend(rows)
        detail.append(
            {"project": project.project, "commit": project.commit, "records": len(rows)}
        )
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


def main() -> int:
    parser = argparse.ArgumentParser(description="Añade código open source como ejemplos seguros")
    parser.add_argument(
        "--sources", type=Path, required=True, help="Carpeta con cada proyecto en dueño/nombre"
    )
    parser.add_argument("--projects", type=Path, default=ROOT / "data/safe_projects.csv")
    parser.add_argument("--dataset", type=Path, default=ROOT / "data/vulnerabilities.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "data/vulnerabilities.csv")
    parser.add_argument("--splits", type=Path, default=ROOT / "data/splits.csv")
    parser.add_argument("--report", type=Path, default=ROOT / "reports/safe_projects_report.json")
    parser.add_argument("--limit", type=int, default=200, help="Ventanas por proyecto")
    parser.add_argument("--per-directory", type=int, default=4, help="Archivos por carpeta")
    args = parser.parse_args()
    report = run(
        args.dataset, args.projects, args.sources, args.output, args.splits, args.report,
        args.limit, args.per_directory,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
