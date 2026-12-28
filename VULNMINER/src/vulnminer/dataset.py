"""Limpieza reproducible del corpus etiquetado."""
from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd

from .catalog import API_CWE, OWASP_CWE

SCHEMA = [
    "record_id",
    "code",
    "language",
    "framework",
    "label",
    "cwe",
    "owasp_categories",
    "api_categories",
    "provenance",
    "source_id",
    "split_group",
    "synthetic",
]

CATEGORY_COLUMNS = ("owasp_categories", "api_categories")
BLANK_LINES_RE = re.compile(r"\n{3,}")

REAL_CODE_SCHEMA = [
    "record_id",
    "pair_id",
    "split",
    "label",
    "language",
    "cwe",
    "provenance",
    "source_id",
    "code",
]


def canonical_code(value: object) -> str:
    """Normaliza saltos y espacios finales sin alterar el contenido del fragmento."""
    text = str(value).replace("\r\n", "\n").replace("\r", "\n")
    lines = [line.rstrip() for line in text.split("\n")]
    text = "\n".join(lines).strip("\n")
    return BLANK_LINES_RE.sub("\n\n", text)


def load_dataset(path: Path) -> pd.DataFrame:
    data = pd.read_csv(path).fillna("")
    if "framework" not in data.columns:
        data["framework"] = ""
    return data


def load_real_code(path: Path) -> pd.DataFrame:
    """Código de proyectos reales, con su proyecto y las categorías que corresponden a su CWE."""
    data = pd.read_csv(path, dtype={"cwe": int}).fillna("")
    data["project"] = data["source_id"].str.split("@").str[0]
    for column, mapping in zip(CATEGORY_COLUMNS, (OWASP_CWE, API_CWE)):
        data[column] = [";".join(mapping.get(cwe, ())) for cwe in data["cwe"]]
    return data


def _unique_tags(values) -> str:
    tags: list[str] = []
    for value in values:
        for tag in str(value).split(";"):
            tag = tag.strip()
            if tag and tag not in tags:
                tags.append(tag)
    return ";".join(tags)


def _dropped_entry(group: pd.DataFrame, reason: str) -> dict[str, object]:
    return {
        "record_ids": [str(x) for x in group["record_id"]],
        "reason": reason,
        "labels": sorted(str(x) for x in group["label"].unique()),
        "cwes": sorted(str(x) for x in group["cwe"].unique()),
        "provenance": sorted(str(x) for x in group["provenance"].unique()),
        "source_ids": [str(x) for x in group["source_id"]],
    }


def clean_dataset(data: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, object]]:
    """Deduplica por código canónico y excluye grupos con etiquetas o CWE contradictorios.

    Un mismo fragmento extraído de dos reglas distintas puede quedar etiquetado como
    seguro y vulnerable a la vez. Esos grupos no se pueden resolver sin revisar el
    contexto original, así que se excluyen y quedan registrados en el reporte de
    calidad en lugar de contaminar el entrenamiento o la evaluación.
    """
    columns = list(data.columns)
    work = data.copy()
    work["_canonical"] = work["code"].map(canonical_code)

    group_sizes = work.groupby("_canonical").size()
    label_conflicts = work.groupby("_canonical")["label"].nunique().gt(1)
    cwe_conflicts = work.groupby("_canonical")["cwe"].nunique().gt(1)
    ambiguous = label_conflicts | cwe_conflicts

    kept_rows: list[pd.Series] = []
    dropped: list[dict[str, object]] = []
    merged_duplicates = 0

    for _canonical, group in work.groupby("_canonical", sort=False):
        labels = set(str(x) for x in group["label"])
        cwes = set(str(x) for x in group["cwe"])
        if len(group) > 1 and (len(labels) > 1 or len(cwes) > 1):
            reason = (
                "etiquetas contradictorias"
                if len(labels) > 1
                else "CWE contradictorio"
            )
            dropped.append(_dropped_entry(group, reason))
            continue
        row = group.iloc[0].copy()
        if len(group) > 1:
            merged_duplicates += int(len(group) - 1)
            for column in CATEGORY_COLUMNS:
                row[column] = _unique_tags(group[column])
        kept_rows.append(row)

    cleaned = pd.DataFrame(kept_rows, columns=columns).reset_index(drop=True)
    if "framework" in cleaned.columns:
        cleaned["framework"] = cleaned["framework"].astype(object).fillna("").astype(str)
    assert not cleaned["code"].duplicated().any(), "quedaron códigos duplicados"
    assert cleaned["record_id"].is_unique, "quedaron record_id duplicados"

    report: dict[str, object] = {
        "input_records": int(len(data)),
        "output_records": int(len(cleaned)),
        "removed_records": int(len(data) - len(cleaned)),
        "duplicate_groups": int((group_sizes > 1).sum()),
        "duplicate_rows_removed": int((group_sizes - 1).clip(lower=0).sum()),
        "merged_duplicate_rows": merged_duplicates,
        "label_conflict_groups": int(label_conflicts.sum()),
        "cwe_conflict_groups": int(cwe_conflicts.sum()),
        "ambiguous_groups": int(ambiguous.sum()),
        "unique_codes": int(cleaned["code"].map(canonical_code).nunique()),
        "labels": {
            str(k): int(v) for k, v in cleaned["label"].value_counts().items()
        },
        "languages": {
            str(k): int(v) for k, v in cleaned["language"].value_counts().items()
        },
        "provenance": {
            str(k): int(v) for k, v in cleaned["provenance"].value_counts().items()
        },
        "dropped": dropped,
    }
    return cleaned, report


def write_quality_report(report: dict[str, object], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
