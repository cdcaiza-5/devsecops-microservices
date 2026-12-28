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

# Las suites de prueba anuncian la respuesta en sus nombres y textos: `badSink`, `ok1`, "safe".
_CLUE_NAME_RE = re.compile(
    r"(?:^|_|\d|(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z]))"
    r"(?i:unsafe|safe|insecure|vulnerable|vuln|good|bad|okay|ok|nok|evil|flaw|fixed|fix"
    r"|noncompliant|compliant|violation|positive|negative|fail(?:ed|ure)?|pass(?:ed)?)"
    r"(?=$|_|\d|[A-Z])"
    r"|^(?:ok|good|bad|safe|unsafe|vuln)[a-z]{0,3}\d*$"
)
_DEFINED_NAME_RE = re.compile(
    r"(?:\b(?:def|class|function|func|fun|fn|module|interface|struct|type|const|let|var|val|void"
    r"|int|char|bool|boolean|String|static|object|package|namespace)\s+\*?"
    r"|\b(?:resource|data)\s+\"[^\"]+\"\s+\")([A-Za-z_$][\w$]*)"
    r"|(?<![\w$.])([A-Za-z_$][\w$]*)\s*(?::=|=(?![=>~]))"
    r"|(?<![\w$.])([A-Za-z_$][\w$]*)\s*\([^()\n]*\)\s*\{"
)
_CLUE_TEXT_RE = re.compile(
    r"(['\"])(?:[^'\"\n]*(?i:(?<![a-z])this[_ ]should|(?:never|always)[_ ]happen"
    r"|\b(?:alsosafe|safe|bad|good|ok)\b)[^'\"\n]*"
    r"|(?i:moresafe|[ab][ _]value|key[ab](?:-\d+)?))\1"
)
_SUITE_HELPER_RE = re.compile(
    r"\b(?:getTheParameter|getTheValue|get_form_parameter|get_safe_value|cryptoAlg[12]"
    r"|hashAlg[12]|BenchmarkTest\d+|benchmark(?:Java|Python)?|CWE\d+\w*)\b"
)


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


def remove_label_clues(code: str) -> str:
    """Quita de una fila de entrenamiento los nombres y textos que delatan su etiqueta.

    Sin esto el modelo aprende que `bad()` es vulnerable y `good()` seguro, algo que ningún
    proyecto real escribe.
    """
    renamed: dict[str, str] = {}
    for match in _DEFINED_NAME_RE.finditer(code):
        name = next(filter(None, match.groups()))
        if _CLUE_NAME_RE.search(name):
            renamed.setdefault(name, f"item{len(renamed) + 1}")
    if renamed:
        names = "|".join(map(re.escape, sorted(renamed, key=len, reverse=True)))
        code = re.sub(rf"(?<![\w$])({names})(?![\w$])", lambda match: renamed[match[1]], code)
    code = _CLUE_TEXT_RE.sub(r"\1text\1", code)
    return _SUITE_HELPER_RE.sub("helper", code)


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
