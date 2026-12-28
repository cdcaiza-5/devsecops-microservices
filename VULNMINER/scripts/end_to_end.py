"""Mide el escáner completo (evidencia + reglas + modelo), no solo el clasificador.

`assessment.json` evalúa el modelo sobre fragmentos aislados. Lo que decide un PR es
`analyze_code`, que puede descartar o añadir hallazgos; este script mide ese resultado.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import joblib
import pandas as pd
from joblib import Parallel, delayed

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from vulnminer.dataset import load_dataset, load_real_code
from vulnminer.policy import DEFAULT_FAIL_ON, is_blocking
from vulnminer.scanner import FILE_LEVEL_EXTENSIONS, IgnoreRules, analyze_code, iter_files, language
from vulnminer.splitting import load_or_create_splits, split_frames

EXTENSION = {
    **{language(Path(f"x{ext}")): ext for ext in sorted(FILE_LEVEL_EXTENSIONS, reverse=True)},
    "JavaScript": ".js",
    "TypeScript": ".ts",
    "C++": ".cpp",
    "Bash": ".sh",
    "Terraform": ".tf",
    "Configuration": ".yml",
}


def _evaluate(model: Path, items: list[tuple[str, str]]) -> list[tuple[bool, bool]]:
    bundle = joblib.load(model)
    results = []
    for name, code in items:
        findings = analyze_code(bundle, code, Path(name))
        blocking = any(is_blocking(item["severity"], DEFAULT_FAIL_ON) for item in findings)
        results.append((bool(findings), blocking))
    return results


def evaluate(model: Path, items: list[tuple[str, str]], jobs: int) -> pd.DataFrame:
    parts = [items[start::jobs] for start in range(jobs)]
    outputs = Parallel(n_jobs=jobs)(delayed(_evaluate)(model, part) for part in parts)
    rows: list[tuple[bool, bool]] = [(False, False)] * len(items)
    for start, output in enumerate(outputs):
        rows[start::jobs] = output
    return pd.DataFrame(rows, columns=["reported", "blocking"])


def _as_files(rows: pd.DataFrame) -> list[tuple[str, str]]:
    return [
        (f"sample{EXTENSION.get(name, '.txt')}", code)
        for name, code in zip(rows["language"], rows["code"], strict=True)
    ]


def _rates(result: pd.DataFrame, vulnerable: pd.Series) -> dict:
    return {
        "vulnerable": int(vulnerable.sum()),
        "safe": int((~vulnerable).sum()),
        **{
            f"{column}_{name}": round(float(result.loc[mask, column].mean()), 4)
            for column in ("reported", "blocking")
            for name, mask in (("recall", vulnerable), ("false_positive_rate", ~vulnerable))
            if mask.any()
        },
    }


def run(
    model: Path,
    dataset: Path,
    splits: Path,
    real_code: Path,
    projects: list[tuple[str, Path]],
    labeled: list[tuple[str, Path]],
    output: Path,
    jobs: int,
) -> dict:
    data = load_dataset(dataset)
    _, _, test = split_frames(data, load_or_create_splits(data, splits))
    result = evaluate(model, _as_files(test), jobs)
    vulnerable = test["label"] == "vulnerable"
    real = load_real_code(real_code)
    fixes = real[(real["split"] == "test") & (real["pair_id"] != "")].reset_index(drop=True)
    report: dict = {
        "model_sha256": hashlib.sha256(model.read_bytes()).hexdigest(),
        "policy": f"severity >= {DEFAULT_FAIL_ON}",
        "test_partition": {
            **_rates(result, vulnerable),
            "by_language": {
                str(lang): _rates(result.loc[index], vulnerable.loc[index])
                for lang, index in test.groupby("language").groups.items()
                if len(index) >= 30
            },
        },
        "real_fixes": _rates(
            evaluate(model, _as_files(fixes), jobs), fixes["label"] == "vulnerable"
        ),
        "projects": {},
        "labeled_sets": {},
    }
    for name, root in projects:
        files = list(iter_files(root, None, None, IgnoreRules.load(root)))
        flagged = evaluate(
            model,
            [(str(path), path.read_text(encoding="utf-8", errors="replace")) for path in files],
            jobs,
        )
        report["projects"][name] = {
            "files": len(files),
            "reported": int(flagged["reported"].sum()),
            "blocking": int(flagged["blocking"].sum()),
        }
    for name, path in labeled:
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]
        flagged = evaluate(model, [(row["path"], row["code"]) for row in rows], jobs)
        report["labeled_sets"][name] = {
            "samples": len(rows),
            "reported": int(flagged["reported"].sum()),
            "blocking": int(flagged["blocking"].sum()),
            "reported_by_category": dict(
                Counter(
                    row["category"]
                    for row, hit in zip(rows, flagged["reported"], strict=True)
                    if hit
                )
            ),
        }
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report


def _named_path(value: str) -> tuple[str, Path]:
    name, separator, path = value.partition("=")
    if not separator:
        raise argparse.ArgumentTypeError("use nombre=ruta")
    return name, Path(path)


def main() -> int:
    parser = argparse.ArgumentParser(description="Evalúa el escáner de extremo a extremo")
    parser.add_argument("--model", type=Path, default=ROOT / "models/vulnminer.joblib")
    parser.add_argument("--dataset", type=Path, default=ROOT / "data/vulnerabilities.csv")
    parser.add_argument("--splits", type=Path, default=ROOT / "data/splits.csv")
    parser.add_argument("--real-code", type=Path, default=ROOT / "data/real_code.csv")
    parser.add_argument(
        "--project", type=_named_path, action="append", default=[],
        help="nombre=ruta de un proyecto sin etiquetar: cuenta los archivos señalados",
    )
    parser.add_argument(
        "--labeled", type=_named_path, action="append", default=[],
        help="nombre=ruta de un JSONL con path, code y category (todas vulnerables)",
    )
    parser.add_argument("--output", type=Path, default=ROOT / "reports/end_to_end.json")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    report = run(
        args.model, args.dataset, args.splits, args.real_code, args.project, args.labeled,
        args.output, args.jobs,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
