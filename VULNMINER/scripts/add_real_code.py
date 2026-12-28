"""Construye `data/real_code.csv`: código de proyectos reales antes y después de un arreglo.

El corpus curado enseña cómo se ve un fallo de libro. Aquí cada arreglo de seguridad publicado
aporta la misma zona antes (vulnerable) y después (segura), en ventanas del tamaño que puntúa el
escáner. Se suman alertas de análisis estático que el arreglo eliminó (reales) o que siguen ahí
(falsas alarmas). Los proyectos se reparten enteros: ninguno entrena y evalúa a la vez.

`docs/FUENTES.md` explica cómo descargar las fuentes.
"""
from __future__ import annotations

import argparse
import difflib
import gzip
import hashlib
import io
import json
import re
import sys
import zipfile
from collections import Counter
from collections.abc import Iterator
from pathlib import Path
from typing import NamedTuple

import pandas as pd
from joblib import Parallel, delayed

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from vulnminer.dataset import REAL_CODE_SCHEMA
from vulnminer.features import strip_comments
from vulnminer.scanner import evidences_for

CVEFIXES = "CVEfixes 1.0.8"
JSVUL = "JsVul"
ADVISORIES = "GitHub Advisory Database"
SEMGREP_ALERTS = "Alertas Semgrep etiquetadas"
OWN_ALERTS = "Alertas propias"

LANGUAGES = {
    ".java": "Java", ".py": "Python", ".js": "JavaScript", ".mjs": "JavaScript",
    ".cjs": "JavaScript", ".jsx": "JavaScript", ".ts": "TypeScript", ".tsx": "TypeScript",
    ".php": "PHP", ".rb": "Ruby", ".go": "Go", ".cs": "C#", ".kt": "Kotlin", ".scala": "Scala",
}
SKIP_PATH_RE = re.compile(
    r"(?i)(?:^|/)(?:tests?|__tests__|specs?|e2e|fixtures?|vendor|node_modules|third_party|dist"
    r"|build|docs?|examples?|locales?|i18n|lang)/"
    r"|[._-](?:test|spec|min)\.|(?:^|/)test_|_test\.|\.d\.ts$|(?:Test|Tests|IT)\.java$"
)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
KEY_RE = re.compile(r"(?<=['\"])(?=[^'\"\s]*\d)[\w+/=-]{20,}(?=['\"])")
VERSION_RE = re.compile(r"\d+(?:\.\d+)+[\w-]*")
# Debilidades propias de aplicaciones web y API; quedan fuera las de memoria, típicas de C/C++.
WEB_CWES = {
    20, 22, 23, 36, 73, 74, 77, 78, 79, 80, 88, 89, 90, 91, 93, 94, 95, 98, 113, 116, 184, 200,
    203, 208, 209, 212, 269, 276, 280, 281, 284, 285, 287, 288, 290, 294, 295, 306, 307, 311,
    312, 319, 326, 327, 328, 330, 331, 338, 345, 346, 347, 352, 354, 384, 400, 434, 444, 451,
    470, 502, 521, 522, 532, 538, 548, 552, 565, 601, 610, 611, 613, 614, 620, 639, 640, 641,
    668, 697, 706, 732, 755, 770, 776, 798, 829, 862, 863, 915, 916, 917, 918, 942, 943, 1021,
    1236, 1321, 1333, 1336,
}
ADVISORY_ECOSYSTEMS = {"npm", "PyPI", "Maven"}
# El archivo de alertas de 2026 abrevia los campos del de 2023-2025.
ALERT_FIELDS = {
    "sha": "fix_commit", "lang": "language", "line": "start_line",
    "ctx_start": "context_start_line",
}
# Con estos proyectos se miden las falsas alarmas, así que no pueden entrenar.
MEASURED_REPOSITORIES = {
    "bookstack", "halo", "mealie", "immich", "crapi", "spring-petclinic-microservices",
    "ghostfolio", "paperless-ngx", "firefly-iii", "apollo",
}
SPLIT_ORDER = ("train", "val", "test")

CONTEXT = 3
WINDOW = 2 * CONTEXT + 1
MAX_GAP = 6
MAX_CHANGES = 6
MIN_CHARS = 25
MAX_LINE_LENGTH = 400
MAX_DIFF_CHARS = {CVEFIXES: 40_000, ADVISORIES: 60_000}
MAX_FUNCTION_LINES = 500


class Fix(NamedTuple):
    provenance: str
    project: str
    commit: str
    cwe: int
    diff: str


class Hunk(NamedTuple):
    path: str
    language: str
    lines: list[str]

    def side(self, sign: str) -> list[tuple[int, str]]:
        """Líneas de antes (`-`) o de después (`+`) del arreglo, con su posición en el hunk."""
        other = "+" if sign == "-" else "-"
        return [(at, line[1:]) for at, line in enumerate(self.lines) if line[0] != other]


def digest(*parts: str) -> str:
    return hashlib.sha256("\0".join(parts).encode("utf-8")).hexdigest()[:16]


def squash(code: str) -> str:
    return re.sub(r"\s+", "", code)


def cwe_number(value: str) -> int:
    match = re.match(r"CWE-(\d+)", value or "")
    return int(match[1]) if match else 0


def project_name(value: str) -> str:
    path = re.sub(r"^https?://(?:www\.)?github\.com/", "", value.lower().rstrip("/"))
    return "/".join(path.split("/")[:2]).removesuffix(".git")


def repository(project: str) -> str:
    """Nombre sin dueño: un fork cuenta como el mismo proyecto que el original."""
    return project.lower().split("/")[-1]


def snippet(lines: list[str]) -> str:
    """Fragmento sin comentarios ni líneas vacías, con correos y claves enmascarados."""
    code = strip_comments("\n".join(lines))
    code = KEY_RE.sub("EXAMPLE_KEY", EMAIL_RE.sub("user@example.com", code))
    return "\n".join(line.rstrip() for line in code.split("\n") if line.strip())


def read_cvefixes(path: Path) -> tuple[set[str], list[Fix]]:
    """Todos los commits del archivo y, aparte, los arreglos utilizables."""
    import pyarrow.parquet as parquet

    columns = ["repo_url", "hash", "cwe_id", "diff_with_context"]
    commits: set[str] = set()
    fixes: list[Fix] = []
    for batch in parquet.ParquetFile(path).iter_batches(batch_size=64, columns=columns):
        for row in batch.to_pylist():
            commit, cwe, diff = row["hash"].lower(), cwe_number(row["cwe_id"]), row["diff_with_context"]
            commits.add(commit)
            # Hay diffs de más de 100 MB: se descartan aquí para no acumularlos en memoria.
            if cwe in WEB_CWES and diff and len(diff) <= MAX_DIFF_CHARS[CVEFIXES]:
                fixes.append(Fix(CVEFIXES, project_name(row["repo_url"]), commit, cwe, diff))
    return commits, fixes


def read_jsvul(path: Path) -> list[Fix]:
    functions: dict[str, dict] = {}
    with zipfile.ZipFile(path) as archive:
        for name in archive.namelist():
            if name.endswith(".jsonl") and "__MACOSX" not in name:
                with io.TextIOWrapper(archive.open(name), encoding="utf-8") as lines:
                    functions.update((row["id"], row) for row in map(json.loads, lines))
    fixes = []
    for row in functions.values():
        fixed = functions.get(row["paired_id"])
        if row["label"] != 1 or not fixed:
            continue
        before, after = (item["body"].replace("\r", "").split("\n") for item in (row, fixed))
        if max(len(before), len(after)) > MAX_FUNCTION_LINES:
            continue
        # Con contexto ilimitado, la función completa queda en un solo hunk.
        changes = list(difflib.unified_diff(before, after, n=MAX_FUNCTION_LINES, lineterm=""))[2:]
        header = [f"diff --git a/{row['file']} b/{row['file']}", f"+++ b/{row['file']}"]
        cwe = cwe_number((row.get("cwe") or [""])[0])
        fixes.append(
            Fix(JSVUL, project_name(row["project"]), row["sha"], cwe, "\n".join(header + changes))
        )
    return fixes


def read_advisories(commits: list[dict], folder: Path) -> list[Fix]:
    fixes = []
    for commit in commits:
        path = folder / f"{commit['sha']}.diff"
        if path.is_file() and path.stat().st_size <= MAX_DIFF_CHARS[ADVISORIES]:
            cwe = next(number for number in map(cwe_number, commit["cwe"]) if number in WEB_CWES)
            diff = path.read_text(encoding="utf-8", errors="replace")
            fixes.append(Fix(ADVISORIES, project_name(commit["repo"]), commit["sha"], cwe, diff))
    return fixes


def read_alerts(path: Path) -> list[dict]:
    rows = []
    with gzip.open(path, "rt", encoding="utf-8") as lines:
        for line in lines:
            alert = {ALERT_FIELDS.get(key, key): value for key, value in json.loads(line).items()}
            context = alert["context"].split("\n")
            at = alert["start_line"] - alert["context_start_line"]
            if alert["label"] == "unknown" or not 0 <= at < len(context):
                continue
            rows.append(
                {
                    "provenance": SEMGREP_ALERTS,
                    "project": project_name(alert["repo"]),
                    "commit": alert["fix_commit"],
                    "path": alert["file_path"],
                    "language": alert["language"],
                    "cwe": cwe_number((alert["rule_cwe"] or [""])[0]),
                    "label": "vulnerable" if alert["label"] == "real" else "safe",
                    "code": snippet(around(context, at)),
                }
            )
    return rows


def pending_advisories(commits: Path, known: set[str], splits: dict[str, str]) -> list[dict]:
    """Arreglos con aviso publicado que CVEfixes no trae, solo de proyectos de entrenamiento."""
    pending: dict[str, dict] = {}
    for commit in json.loads(commits.read_text(encoding="utf-8")):
        sha = commit["sha"].lower()
        if (
            sha not in known
            and re.fullmatch(r"[0-9a-f]{40}", sha)
            and re.fullmatch(r"[\w.-]+/[\w.-]+", commit["repo"])
            and ADVISORY_ECOSYSTEMS & set(commit["eco"])
            and WEB_CWES & set(map(cwe_number, commit["cwe"]))
            and splits.get(repository(commit["repo"]), "train") == "train"
        ):
            pending.setdefault(sha, {**commit, "sha": sha})
    return [pending[sha] for sha in sorted(pending)]


def hunks(diff: str) -> Iterator[Hunk]:
    for section in re.split(r"(?m)^diff --git ", diff)[1:]:
        target = re.search(r"(?m)^\+\+\+ b/(.+)$", section)
        path = target[1].strip() if target else ""
        language = LANGUAGES.get(Path(path).suffix.lower())
        if not language or SKIP_PATH_RE.search(path):
            continue
        for body in re.split(r"(?m)^@@[^\n]*@@[^\n]*\n", section)[1:]:
            lines = [line for line in body.split("\n") if line[:1] in (" ", "+", "-")]
            yield Hunk(path, language, lines)


def is_relevant_change(before: str, after: str) -> bool:
    """Subir el número de versión acompaña al arreglo, pero no es el arreglo."""
    return VERSION_RE.sub("", squash(before)) != VERSION_RE.sub("", squash(after))


def around(lines: list[str], at: int) -> list[str]:
    return lines[max(0, at - CONTEXT) : at + CONTEXT + 1]


def _is_code(line: str) -> bool:
    return bool(re.search(r"\w", line)) and not re.match(r"\s*(?://|#|\*|/\*|<!--)", line)


def change_groups(hunk: Hunk) -> list[list[int]]:
    """Posiciones cambiadas, juntando las que están a pocas líneas entre sí."""
    groups: list[list[int]] = []
    for at, line in enumerate(hunk.lines):
        if line[0] == " " or not _is_code(line[1:]):
            continue
        if groups and at - groups[-1][-1] <= MAX_GAP:
            groups[-1].append(at)
        else:
            groups.append([at])
    return groups


def change_window(hunk: Hunk, group: list[int], sign: str) -> str:
    """Siete líneas de un lado del arreglo, centradas en lo que ese lado cambió."""
    side = hunk.side(sign)
    touched = [at for at in group if hunk.lines[at][0] == sign]
    center = touched[len(touched) // 2] if touched else group[0]
    nearest = min(
        range(len(side)),
        key=lambda index: (abs(side[index][0] - center), side[index][0] < center),
        default=0,
    )
    start = max(0, min(nearest - CONTEXT, len(side) - WINDOW))
    return snippet([text for _, text in side[start : start + WINDOW]])


def own_alerts(hunk: Hunk) -> Iterator[tuple[str, str]]:
    """Líneas que señalan nuestras evidencias: reales si el arreglo las quita, falsas si siguen."""
    before, after = hunk.side("-"), hunk.side("+")
    changed = [at for at, line in enumerate(hunk.lines) if line[0] != " " and line[1:].strip()]

    def flagged(side: list[tuple[int, str]]) -> list[tuple[int, str]]:
        text = "\n".join(line for _, line in side)
        return [(number - 1, kind) for number, kind, _ in evidences_for(text, Path(hunk.path))]

    old, new = flagged(before), flagged(after)
    persistent = {(kind, squash(after[index][1])) for index, kind in new}
    kinds_before, kinds_after = (Counter(kind for _, kind in side) for side in (old, new))
    for index, kind in old:
        at, line = before[index]
        next_to_change = any(abs(at - other) <= 2 for other in changed)
        if changed and (kind, squash(line)) in persistent:
            label = "safe"
        elif next_to_change and kinds_after[kind] < kinds_before[kind]:
            label = "vulnerable"
        else:
            continue
        yield label, snippet(around([text for _, text in before], index))


def fix_units(fix: Fix) -> list[list[dict]]:
    """Unidades de un arreglo: pares antes/después completos y alertas propias sueltas."""
    pairs: list[list[dict]] = []
    alerts: list[list[dict]] = []
    changes = 0
    for hunk in hunks(fix.diff):
        base = {
            "provenance": fix.provenance, "project": fix.project, "commit": fix.commit,
            "path": hunk.path, "language": hunk.language, "cwe": fix.cwe,
        }
        for group in change_groups(hunk):
            changes += 1
            before, after = (change_window(hunk, group, sign) for sign in "-+")
            if is_relevant_change(before, after):
                pair_id = digest(squash(before), squash(after))
                pairs.append(
                    [
                        {**base, "pair_id": pair_id, "label": "vulnerable", "code": before},
                        {**base, "pair_id": pair_id, "label": "safe", "code": after},
                    ]
                )
        if fix.provenance != JSVUL:
            alerts += [
                [{**base, "provenance": OWN_ALERTS, "label": label, "code": code}]
                for label, code in own_alerts(hunk)
            ]
    # Un arreglo muy repartido suele mezclar cambios que no son de seguridad.
    return (pairs if changes <= MAX_CHANGES else []) + alerts


def hash_split(project: str) -> str:
    bucket = int(hashlib.sha1(f"https://github.com/{project}".encode()).hexdigest(), 16) % 100
    return "train" if bucket < 55 else "val" if bucket < 70 else "test"


def assign_splits(evaluated: set[str], ordinary: set[str]) -> dict[str, str]:
    """Partición de cada repositorio evaluable; cualquier otro solo puede entrenar.

    Entre repositorios con el mismo nombre (forks) manda la partición más reservada.
    """
    splits: dict[str, str] = {}
    for project in evaluated:
        name = repository(project)
        splits[name] = max(splits.get(name, "train"), hash_split(project), key=SPLIT_ORDER.index)
    # Su código corriente ya entrena (`data/safe_projects.csv`).
    splits.update({repository(project): "train" for project in ordinary})
    splits.update(dict.fromkeys(MEASURED_REPOSITORIES, "test"))
    return splits


def usable(unit: list[dict]) -> bool:
    return all(
        len(squash(row["code"])) >= MIN_CHARS
        and max(map(len, row["code"].split("\n"))) <= MAX_LINE_LENGTH
        for row in unit
    )


def distinct_units(units: list[list[dict]]) -> list[list[dict]]:
    """Un ejemplar de cada par y de cada alerta por proyecto; ante la duda, la alerta es real."""
    seen: dict[tuple, list[dict]] = {}
    for unit in sorted(units, key=lambda unit: unit[0]["label"] != "vulnerable"):
        row = unit[0]
        key = (row.get("pair_id") or (row["provenance"], row["project"], squash(row["code"])),)
        seen.setdefault(key, unit)
    return list(seen.values())


def split_units(units: list[list[dict]], splits: dict[str, str]) -> list[dict]:
    """Asigna la partición y quita el código que ya está en una partición más reservada."""
    rows: list[dict] = []
    reserved: set[str] = set()
    for split in reversed(SPLIT_ORDER):
        kept = [
            row
            for unit in units
            if splits.get(repository(unit[0]["project"]), "train") == split
            and reserved.isdisjoint(squash(row["code"]) for row in unit)
            for row in unit
        ]
        rows += [{**row, "split": split} for row in kept]
        reserved |= {squash(row["code"]) for row in kept}
    return rows


def to_frame(rows: list[dict]) -> pd.DataFrame:
    data = pd.DataFrame(rows).fillna({"pair_id": ""})
    data["source_id"] = data["project"] + "@" + data["commit"].str[:12] + ":" + data["path"]
    data["record_id"] = [
        digest(row.provenance, row.source_id, row.pair_id, row.label, row.code)
        for row in data.itertuples()
    ]
    return data[REAL_CODE_SCHEMA].sort_values("record_id", ignore_index=True)


def summary(data: pd.DataFrame) -> dict:
    projects = data["source_id"].str.split("@").str[0]
    return {
        "records": len(data),
        "fix_pairs": int(data.loc[data["pair_id"] != "", "pair_id"].nunique()),
        "projects": int(projects.nunique()),
        "projects_by_split": projects.groupby(data["split"]).nunique().to_dict(),
        "by_split": {
            split: {
                provenance: rows["label"].value_counts().to_dict()
                for provenance, rows in part.groupby("provenance")
            }
            for split, part in data.groupby("split")
        },
        "by_language": data["language"].value_counts().to_dict(),
    }


def run(
    sources: Path, safe_projects: Path, output: Path, report: Path, jobs: int, list_pending: bool
) -> None:
    parallel = Parallel(n_jobs=jobs)
    known: set[str] = set()
    cvefixes: list[Fix] = []
    for path in sorted((sources / "cvefixes").glob("*.parquet")):
        commits, fixes = read_cvefixes(path)
        known |= commits
        cvefixes += fixes
    alerts = [row for path in sorted((sources / "alerts").glob("*.gz")) for row in read_alerts(path)]
    splits = assign_splits(
        {item.project for item in cvefixes} | {row["project"] for row in alerts},
        set(pd.read_csv(safe_projects)["project"]),
    )
    pending = pending_advisories(
        sources / "advisory_fix_commits_2023_2025.json", known, splits
    )
    if list_pending:
        print("\n".join(f"{commit['repo']} {commit['sha']}" for commit in pending))
        return
    advisories = read_advisories(pending, sources / "advisories")
    jsvul = [
        fix
        for fix in read_jsvul(sources / "js_vul_pairs_only.zip")
        if splits.get(repository(fix.project), "train") == "train"
    ]
    units = [[row] for row in alerts] + [
        unit
        for part in parallel(
            delayed(fix_units)(fix) for fix in cvefixes + jsvul + advisories
        )
        for unit in part
    ]
    data = to_frame(split_units(distinct_units(list(filter(usable, units))), splits))
    data.to_csv(output, index=False, encoding="utf-8")
    text = json.dumps(summary(data), indent=2, ensure_ascii=False)
    report.write_text(text + "\n", encoding="utf-8")
    print(text)


def main() -> int:
    parser = argparse.ArgumentParser(description="Construye el corpus de código real")
    parser.add_argument("--sources", type=Path, required=True, help="Carpeta de fuentes descargadas")
    parser.add_argument("--safe-projects", type=Path, default=ROOT / "data/safe_projects.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "data/real_code.csv")
    parser.add_argument("--report", type=Path, default=ROOT / "reports/real_code_report.json")
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument(
        "--list-advisories", action="store_true",
        help="Solo escribe `dueño/repositorio commit` de los arreglos que hay que descargar",
    )
    args = parser.parse_args()
    run(
        args.sources, args.safe_projects, args.output, args.report, args.jobs, args.list_advisories
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
