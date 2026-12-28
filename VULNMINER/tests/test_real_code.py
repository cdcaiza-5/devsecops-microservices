"""Código de proyectos reales: importación, limpieza, métricas y umbrales."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest

import joblib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]

import add_real_code
import train
from add_real_code import Fix, assign_splits, fix_units, split_units
from add_safe_projects import project_rows
from real_code_metrics import fix_pairs, pair_accuracy
from vulnminer.dataset import load_dataset, load_real_code, remove_label_clues
from vulnminer.features import make_vectorizer, strip_comments
from vulnminer.splitting import SAFE_PROJECTS_PROVENANCE

FIX = """diff --git a/src/users.py b/src/users.py
--- a/src/users.py
+++ b/src/users.py
@@ -1,9 +1,9 @@
 import sqlite3

 def find(connection, name):
     # Ana (ana@example.org) pidió buscar por nombre
     cursor = connection.cursor()
-    cursor.execute("SELECT * FROM users WHERE name = '" + name + "'")
+    cursor.execute("SELECT * FROM users WHERE name = ?", (name,))
     return cursor.fetchall()
@@ -40,3 +40,3 @@
 NAME = "users"
-VERSION = "1.4.2"
+VERSION = "1.4.3"
 AUTHOR = "equipo"
diff --git a/tests/test_users.py b/tests/test_users.py
--- a/tests/test_users.py
+++ b/tests/test_users.py
@@ -1,2 +1,2 @@
-assert find(connection, "ana") == []
+assert find(connection, "ana'--") == []
"""


class StripCommentsTests(unittest.TestCase):
    def test_removes_comments_and_keeps_strings_and_line_breaks(self):
        cases = {
            'url = "http://a/b" // nota\nrun()': 'url = "http://a/b" \nrun()',
            'glob("src/**/*.js"); run("*/")': 'glob("src/**/*.js"); run("*/")',
            "a /* uno\ndos */ b": "a \n b",
            "x = 1 # nota\n# otra\n#include <a>": "x = 1 \n\n#include <a>",
            "#[Route('/x')]\nrun();": "#[Route('/x')]\nrun();",
            " * sigue la nota\n */\nrun()": "\n\nrun()",
            "s = 'it\\'s // texto' // nota": "s = 'it\\'s // texto' ",
            "`a // b` // nota": "`a // b` ",
        }
        for code, expected in cases.items():
            with self.subTest(code=code):
                self.assertEqual(strip_comments(code), expected)

    def test_unclosed_comment_does_not_hide_the_rest(self):
        self.assertEqual(strip_comments("a() /* nota\nb()\nc()"), "a() \nb()\nc()")

    def test_hostile_input_finishes(self):
        # El autor del PR elige el código: un comentario o cadena sin cerrar no puede colgar el control.
        units = ["/* ", "/*\n", "<!-- ", "'\\", "\\'", "`", '"""', "`\\", " *", "'\"`", "\t\n"]
        script = (
            "import json, sys; from vulnminer.features import strip_comments\n"
            "for code in json.load(sys.stdin): strip_comments(code)\n"
        )
        subprocess.run(
            [sys.executable, "-c", script],
            input=json.dumps([unit * (400_000 // len(unit)) for unit in units]),
            env={"PYTHONPATH": str(ROOT / "src")},
            text=True,
            timeout=60,
            check=True,
        )

    def test_model_features_ignore_comments(self):
        code = "def find(name):\n    return query(name)\n"
        vectorizer = make_vectorizer().fit([code, code, "x = 1\n", "x = 1\n"])
        commented = "def find(name):  # vulnerable: inyección\n    return query(name)\n"
        difference = vectorizer.transform([code]) - vectorizer.transform([commented])
        self.assertAlmostEqual(abs(difference).max(), 0.0)


class LabelClueTests(unittest.TestCase):
    def test_names_and_texts_that_reveal_the_label_are_neutral(self):
        self.assertEqual(
            remove_label_clues("def bad_sink(x):\n    return bad_sink(x)"),
            "def item1(x):\n    return item1(x)",
        )
        self.assertEqual(remove_label_clues('value = "safe"'), 'value = "text"')
        self.assertEqual(remove_label_clues("BenchmarkTest00042.run()"), "helper.run()")

    def test_ordinary_code_stays_the_same(self):
        for code in ("password = read()\ntokens = 1", "const link = isSafe(url);"):
            self.assertEqual(remove_label_clues(code), code)


class RealCodeImportTests(unittest.TestCase):
    def units(self, diff: str = FIX) -> list[list[dict]]:
        return fix_units(Fix(add_real_code.CVEFIXES, "dueño/tienda", "a" * 40, 89, diff))

    def test_a_fix_gives_the_same_place_before_and_after(self):
        pairs = [unit for unit in self.units() if len(unit) == 2]
        self.assertEqual(len(pairs), 1, "ni la versión ni las pruebas son parte del arreglo")
        vulnerable, fixed = pairs[0]
        self.assertEqual([vulnerable["label"], fixed["label"]], ["vulnerable", "safe"])
        self.assertIn("name + \"'\"", vulnerable["code"])
        self.assertIn("name = ?", fixed["code"])
        self.assertNotIn("Ana", vulnerable["code"])

    def test_personal_data_and_keys_are_masked(self):
        code = add_real_code.snippet(["mail = 'ana@correo.ec'", "key = 'a8Zk20dkQp1mxW93jdLs'"])
        self.assertEqual(code, "mail = 'user@example.com'\nkey = 'EXAMPLE_KEY'")

    def test_own_alerts_are_real_only_if_the_fix_removes_them(self):
        diff = (
            "diff --git a/config.py b/config.py\n--- a/config.py\n+++ b/config.py\n@@ -1,8 +1,8 @@\n"
            " import yaml\n def read(path):\n     with open(path) as file:\n"
            "-        return yaml.load(file)\n+        return yaml.safe_load(file)\n"
            " def digest(text):\n     name = text.strip()\n     print(name)\n"
            "     return hashlib.md5(name)\n"
        )
        labels = {
            unit[0]["code"].split("\n")[-1].strip(): unit[0]["label"]
            for unit in self.units(diff)
            if len(unit) == 1
        }
        self.assertEqual(labels["return hashlib.md5(name)"], "safe")
        self.assertIn("vulnerable", labels.values())

    def test_forks_share_the_most_reserved_split(self):
        projects = {f"dueño{number}/tienda" for number in range(30)}
        self.assertEqual(assign_splits(projects, set()), {
            "tienda": "test", **dict.fromkeys(add_real_code.MEASURED_REPOSITORIES, "test")
        })
        self.assertEqual(assign_splits(projects, {"otro/Tienda"})["tienda"], "train")

    def test_reserved_code_is_removed_from_the_other_splits(self):
        def unit(project: str, *codes: str) -> list[dict]:
            return [{"project": project, "code": code} for code in codes]

        rows = split_units(
            [unit("a/examen", "x = 1"), unit("a/libre", "x  =  1", "y = 2"), unit("a/libre", "z")],
            {"examen": "test"},
        )
        self.assertEqual([(row["split"], row["code"]) for row in rows], [("test", "x = 1"), ("train", "z")])


class RealCodeDatasetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_real_code(ROOT / "data/real_code.csv")
        cls.repository = cls.data["project"].str.split("/").str[-1]

    def test_no_project_or_code_is_in_two_splits(self):
        code = self.data["code"].str.replace(r"\s+", "", regex=True)
        for key in (self.repository, code):
            self.assertEqual(self.data["split"].groupby(key).nunique().max(), 1)

    def test_every_fix_has_both_sides(self):
        pairs = self.data[self.data["pair_id"] != ""].groupby("pair_id")["label"]
        self.assertTrue((pairs.agg(set).map(len) == 2).all())
        self.assertEqual(pairs.size().max(), 2)
        self.assertTrue(self.data["record_id"].is_unique)

    def test_projects_used_to_measure_false_alarms_do_not_train(self):
        measured = self.repository.isin(add_real_code.MEASURED_REPOSITORIES)
        self.assertEqual(set(self.data.loc[measured, "split"]), {"test"})

    def test_projects_with_ordinary_training_code_are_not_evaluated(self):
        ordinary = pd.read_csv(ROOT / "data/safe_projects.csv")["project"].str.lower()
        trained = self.repository.isin(ordinary.str.split("/").str[-1])
        self.assertLessEqual(set(self.data.loc[trained, "split"]), {"train"})

    def test_curated_evaluation_code_does_not_train(self):
        curated = load_dataset(ROOT / "data/vulnerabilities.csv")
        splits = pd.read_csv(ROOT / "data/splits.csv", index_col="record_id")["split"]
        evaluated = curated[curated["record_id"].map(splits) != "train"]
        self.assertTrue(set(evaluated["code"]).isdisjoint(self.data["code"]))


class SafeProjectImportTests(unittest.TestCase):
    def test_tiny_files_count_and_minified_code_does_not(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "a.ts").write_text("export * from './b';\n", encoding="utf-8")
            (root / "b.ts").write_text("// solo un comentario\n", encoding="utf-8")
            (root / "c.js").write_text("var a=1;" * 100, encoding="utf-8")
            rows = project_rows("dueño/x", root, 10, 10)
        self.assertEqual([row["code"] for row in rows], ["export * from './b';"])

    def test_every_listed_project_is_in_the_dataset(self):
        data = load_dataset(ROOT / "data/vulnerabilities.csv")
        sources = data.loc[data["provenance"] == SAFE_PROJECTS_PROVENANCE, "source_id"]
        listed = pd.read_csv(ROOT / "data/safe_projects.csv")["project"]
        self.assertEqual(set(sources.str.split(":").str[0]), set(listed))


class RealCodeMetricTests(unittest.TestCase):
    def test_code_size_alone_is_worth_half(self):
        rows = pd.DataFrame(
            [
                {"pair_id": pair, "label": label, "project": "p", "code": "x" * size}
                for pair, before, after in (("a", 5, 9), ("b", 5, 8), ("c", 5, 7), ("d", 6, 2))
                for label, size in (("vulnerable", before), ("safe", after))
            ]
        )
        shorter_is_worse = -rows["code"].str.len().to_numpy()
        self.assertEqual(pair_accuracy(fix_pairs(rows, shorter_is_worse)), 0.5)
        perfect = (rows["label"] == "vulnerable").to_numpy(float)
        self.assertEqual(pair_accuracy(fix_pairs(rows, perfect)), 1.0)


class ThresholdTests(unittest.TestCase):
    def test_thresholds_leave_the_admitted_share_of_ordinary_code_above(self):
        scores = np.linspace(0, 1, 1001)
        chosen = train.thresholds_for(scores)
        for name, rate in train.MAX_FALSE_ALARM_RATE.items():
            self.assertAlmostEqual((scores > chosen[name]["threshold"]).mean(), rate, places=2)

    def test_real_and_false_alerts_weigh_the_same(self):
        curated = pd.DataFrame({"provenance": ["Semgrep Community Rules"], "label": ["safe"], "code": ["a"]})
        real = pd.DataFrame(
            {
                "provenance": [add_real_code.OWN_ALERTS] * 4,
                "label": ["vulnerable", "safe", "safe", "safe"],
                "code": ["b", "c", "d", "e"],
            }
        )
        weights = train.learning_rows(curated, real).groupby(["provenance", "label"])["weight"].sum()
        self.assertEqual(weights["Semgrep Community Rules", "safe"], 1.0)
        self.assertEqual(
            weights[add_real_code.OWN_ALERTS, "vulnerable"], weights[add_real_code.OWN_ALERTS, "safe"]
        )

    def test_shipped_model_matches_its_report_and_data(self):
        bundle = joblib.load(ROOT / "models/vulnminer.joblib")
        assessment = json.loads((ROOT / "reports/assessment.json").read_text(encoding="utf-8"))
        for key in ("warning_threshold", "blocking_threshold"):
            self.assertEqual(bundle[key], assessment[key])
        self.assertLess(bundle["warning_threshold"], bundle["blocking_threshold"])
        data = (ROOT / "data/real_code.csv").read_bytes()
        self.assertEqual(bundle["real_code_sha256"], hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    unittest.main()
