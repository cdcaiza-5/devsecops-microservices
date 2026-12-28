from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import pandas as pd

from vulnminer.dataset import SCHEMA, canonical_code, clean_dataset, load_dataset
from vulnminer.splitting import (
    build_split_manifest,
    load_or_create_splits,
    split_frames,
    validate_splits,
)


def row(record_id, code, label, cwe, provenance="Semgrep Community Rules", source_id=None):
    return {
        "record_id": record_id,
        "code": code,
        "language": "Java",
        "label": label,
        "cwe": cwe,
        "owasp_categories": "A05:2025" if cwe == 89 else "",
        "api_categories": "",
        "provenance": provenance,
        "source_id": source_id or record_id,
        "split_group": source_id or record_id,
        "synthetic": False,
    }


class DatasetTests(unittest.TestCase):
    def test_canonical_code_normalizes_line_endings_and_trailing_space(self):
        self.assertEqual(canonical_code("a  \r\nb\r\n\r\n\r\nc"), "a\nb\n\nc")

    def test_clean_dataset_merges_identical_rows_and_drops_conflicts(self):
        frame = pd.DataFrame(
            [
                row("a", "x = 1\n", "vulnerable", 89, source_id="rule-a"),
                row("b", "x = 1", "vulnerable", 89, source_id="rule-b"),
                row("c", "y = 2", "vulnerable", 89),
                row("d", "y = 2", "safe", 89),
                row("e", "z = 3", "safe", 79),
                row("f", "z = 3", "safe", 89),
            ],
            columns=SCHEMA,
        )
        cleaned, report = clean_dataset(frame)
        self.assertEqual(len(cleaned), 1)
        self.assertEqual(canonical_code(cleaned.iloc[0]["code"]), "x = 1")
        self.assertEqual(report["label_conflict_groups"], 1)
        self.assertEqual(report["cwe_conflict_groups"], 1)
        self.assertEqual(report["removed_records"], 5)
        self.assertFalse(cleaned["code"].duplicated().any())

    def test_real_dataset_has_no_duplicates_or_conflicts(self):
        data = load_dataset(ROOT / "data/vulnerabilities.csv")
        self.assertGreaterEqual(len(data), 500)
        self.assertGreaterEqual((data["label"] == "safe").sum(), 100)
        self.assertFalse(data["code"].duplicated().any())
        self.assertFalse(data["record_id"].duplicated().any())
        conflicts = data.groupby("code")["label"].nunique().gt(1).sum()
        self.assertEqual(int(conflicts), 0)
        cwe_conflicts = data.groupby("code")["cwe"].nunique().gt(1).sum()
        self.assertEqual(int(cwe_conflicts), 0)

    def test_split_manifest_covers_every_record_without_leakage(self):
        data = load_dataset(ROOT / "data/vulnerabilities.csv")
        manifest = load_or_create_splits(data, ROOT / "data/splits.csv")
        summary = validate_splits(data, manifest)
        self.assertEqual(summary["total"], len(data))
        self.assertEqual(summary["codes_in_multiple_splits"], 0)
        self.assertEqual(set(manifest["split"]), {"train", "val", "test"})
        # Las filas que solo entrenan no cuentan para el reparto 70/15/15.
        divided = summary["total"] - summary["train_only_records"]
        expected = {"train": 0.70, "val": 0.15, "test": 0.15}
        for split, share in expected.items():
            extra = summary["train_only_records"] if split == "train" else 0
            self.assertAlmostEqual((summary["counts"][split] - extra) / divided, share, delta=0.05)

    def test_split_manifest_keeps_synthetic_and_teacher_rows_in_train(self):
        data = load_dataset(ROOT / "data/vulnerabilities.csv")
        manifest = load_or_create_splits(data, ROOT / "data/splits.csv")
        merged = data.merge(manifest, on="record_id")
        train_only = merged["synthetic"].astype(str).str.lower().isin({"true", "1"}) | (
            merged["provenance"] == "Dataset profesor (muestra deduplicada)"
        )
        self.assertTrue((merged.loc[train_only, "split"] == "train").all())

    def test_split_frames_are_disjoint_and_complete(self):
        data = load_dataset(ROOT / "data/vulnerabilities.csv")
        manifest = load_or_create_splits(data, ROOT / "data/splits.csv")
        train, validation, test = split_frames(data, manifest)
        self.assertEqual(len(train) + len(validation) + len(test), len(data))
        self.assertFalse(set(train["record_id"]) & set(test["record_id"]))
        self.assertFalse(set(train["record_id"]) & set(validation["record_id"]))
        self.assertFalse(set(validation["record_id"]) & set(test["record_id"]))

    def test_build_split_manifest_matches_persisted_manifest(self):
        data = load_dataset(ROOT / "data/vulnerabilities.csv")
        expected = pd.read_csv(ROOT / "data/splits.csv", dtype=str)
        generated = build_split_manifest(data)
        merged = expected.merge(generated, on="record_id", suffixes=("_file", "_new"))
        self.assertEqual(len(merged), len(expected))
        self.assertTrue((merged["split_file"] == merged["split_new"]).all())


if __name__ == "__main__":
    unittest.main()
