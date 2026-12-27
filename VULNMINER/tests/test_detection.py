"""Reglas directas, análisis de archivo completo y datos seguros de entrenamiento."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

import joblib
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]

import train
from vulnminer.catalog import API_2023, OWASP_2025, REMEDIATION
from vulnminer.dataset import load_dataset
from vulnminer.policy import SEVERITY_LEVELS
from vulnminer.rules import RULES, rule_matches
from vulnminer.scanner import _html_document, analyze_code, scan
from vulnminer.splitting import SAFE_PROJECTS_PROVENANCE, load_or_create_splits

VULNERABLE = {
    "sql_concatenation": [
        "db.query(\"SELECT * FROM users WHERE name = '\" + name + \"'\");",
        'return $db->query("SELECT * FROM orders ORDER BY " . $value);',
        "String sql = \"DELETE FROM users WHERE id = \" + id;",
    ],
    "sql_interpolation": [
        'cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")',
        "await client.query(`SELECT * FROM users WHERE id = ${id}`);",
    ],
    "predictable_random": [
        "const resetCode = Math.floor(Math.random() * 900000);",
        "String token = String.valueOf(new Random().nextInt());",
    ],
    "weak_password_hash": ["return md5($password);"],
    "secret_logged": ["console.log(password);", 'logger.info("clave %s", user_token)'],
    "html_concatenation": ['return "<p>" + comment + "</p>";'],
    "cors_wildcard": ['res.header("Access-Control-Allow-Origin", "*");'],
    "hardcoded_password_check": ['if (password === "admin123") {'],
    "fail_open": [
        "try:\n    check(user)\nexcept Exception:\n    return True",
        "try { check(user); } catch (e) { return true; }",
    ],
    "error_detail_returned": [
        "try:\n    run()\nexcept Exception as exc:\n    return str(exc)",
        "try { run(); } catch (err) { return err.message; }",
    ],
}
SAFE = [
    'db.query("SELECT * FROM users WHERE name = ?", [name]);',
    'cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))',
    'String sql = "SELECT * FROM " + TABLE_NAME;',
    'String sql = "SELECT id, name " + "FROM users";',
    "const color = palette[Math.floor(Math.random() * palette.length)];",
    "const digest = md5(fileContent);",
    'logger.info("Pedido creado", { orderId });',
    'System.out.println("Pedido creado: " + orderId);',
    'return "<p>" + escapeHtml(comment) + "</p>";',
    'res.header("Access-Control-Allow-Origin", "https://tienda.example.com");',
    'if (password === "") {',
    'const fields = ["password", "email"];',
    "// db.query(\"SELECT * FROM users WHERE id = \" + id)",
    "try { check(user); } catch (e) { return false; }",
]


class RuleTests(unittest.TestCase):
    def test_each_rule_detects_its_pattern(self):
        self.assertEqual(set(VULNERABLE), {rule.name for rule in RULES})
        for name, samples in VULNERABLE.items():
            for code in samples:
                with self.subTest(rule=name, code=code):
                    self.assertIn(name, [rule.name for _, rule in rule_matches(code)])

    def test_safe_equivalents_do_not_match(self):
        for code in SAFE:
            with self.subTest(code=code):
                self.assertEqual([rule.name for _, rule in rule_matches(code)], [])

    def test_rules_use_known_categories_and_severities(self):
        for rule in RULES:
            with self.subTest(rule=rule.name):
                self.assertTrue(rule.owasp)
                self.assertLessEqual(set(rule.owasp), set(OWASP_2025))
                self.assertLessEqual(set(rule.api), set(API_2023))
                self.assertLessEqual({*rule.owasp, *rule.api}, set(REMEDIATION))
                self.assertIn(rule.severity, SEVERITY_LEVELS)

    def test_block_rule_reports_the_line_of_the_handler(self):
        code = "def f(user):\n    try:\n        check(user)\n    except Exception:\n        return True\n"
        self.assertEqual([line for line, _ in rule_matches(code)], [4])

    def test_long_lines_are_still_checked(self):
        line = "x = 1; " * 2_000 + VULNERABLE["sql_concatenation"][0] + " y = 2;" * 2_000
        self.assertEqual([rule.name for _, rule in rule_matches(line)], ["sql_concatenation"])

    def test_hostile_input_finishes(self):
        # El autor del PR elige el código: un patrón que se dispara colgaría el control.
        script = (
            "import sys; from vulnminer.rules import rule_matches\n"
            "rule_matches(sys.argv[1] * (40_000 // len(sys.argv[1])))\n"
        )
        runs = [
            subprocess.Popen(
                [sys.executable, "-c", script, unit], env={"PYTHONPATH": str(ROOT / "src")}
            )
            for unit in ("'select from ", "'<a", "print('a',", "catch(", "catch(e){return ")
        ]
        try:
            for run in runs:
                self.assertEqual(run.wait(timeout=60), 0)
        finally:
            for run in runs:
                run.kill()


class AnalyzeCodeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bundle = joblib.load(ROOT / "models/vulnminer.joblib")

    def test_rule_reports_even_if_the_model_scores_low(self):
        code = '<?php\nfunction orders($db, $value) {\n    return $db->query("SELECT * FROM orders ORDER BY " . $value);\n}\n'
        findings = analyze_code(self.bundle, code, Path("orders.php"))
        self.assertEqual([(item["line"], item["severity"]) for item in findings], [(3, "high")])
        self.assertEqual(findings[0]["owasp"][0]["code"], "A05:2025")

    def test_one_finding_per_line(self):
        code = "db.query(\"SELECT * FROM users WHERE name = '\" + req.query.name + \"'\");\n"
        findings = analyze_code(self.bundle, code, Path("users.js"))
        self.assertEqual([item["line"] for item in findings], [1])

    def test_standard_filter_applies_to_rules(self):
        code = 'res.header("Access-Control-Allow-Origin", "*");\n'
        findings = analyze_code(self.bundle, code, Path("cors.js"), {"api2023"})
        self.assertTrue(all(not item["owasp"] for item in findings))

    def test_file_level_findings_follow_the_bundle_threshold_and_stay_low(self):
        data = load_dataset(ROOT / "data/vulnerabilities.csv")
        code = next(
            code
            for code in data.loc[
                (data["label"] == "vulnerable") & (data["language"] == "Python"), "code"
            ]
            if analyze_code({**self.bundle, "file_threshold": 0.0}, code, Path("a.py"))
            and not analyze_code({**self.bundle, "file_threshold": 1.01}, code, Path("a.py"))
        )
        findings = analyze_code({**self.bundle, "file_threshold": 0.0}, code, Path("a.py"))
        self.assertEqual([(item["line"], item["severity"]) for item in findings], [(None, "low")])
        # Un archivo de configuración no se puntúa completo.
        self.assertEqual(
            analyze_code({**self.bundle, "file_threshold": 0.0}, code, Path("a.yml")), []
        )

    def test_shipped_model_brings_its_file_threshold(self):
        assessment = json.loads((ROOT / "reports/assessment.json").read_text(encoding="utf-8"))
        self.assertEqual(self.bundle["file_threshold"], assessment["file_threshold"])
        selection = assessment["file_threshold_selection"]
        self.assertLessEqual(
            selection["false_positive_rate"], selection["max_false_positive_rate"]
        )


class ReportTests(unittest.TestCase):
    def test_rule_findings_in_unevaluated_categories_are_explained(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "auth.py").write_text(
                "def f(user):\n    try:\n        return check(user)\n"
                "    except Exception:\n        return True\n",
                encoding="utf-8",
            )
            report = scan(Path(folder), ROOT / "models/vulnminer.joblib")
        self.assertNotIn("A10:2025", report["category_coverage"]["owasp_top10_2025"]["evaluated"])
        self.assertEqual(report["summary"]["categories_demonstrated"]["owasp_top10_2025"], {"A10:2025": 1})
        self.assertIn("no evaluada; señalada por regla directa", _html_document(report))


class TrainingTests(unittest.TestCase):
    def test_calibration_shuffles_because_the_corpus_is_sorted_by_source(self):
        self.assertTrue(train.CALIBRATION_FOLDS.shuffle)

    def test_file_threshold_is_the_lowest_within_the_false_positive_limit(self):
        labels = ["safe"] * 20 + ["vulnerable"] * 2
        # Uno de 20 seguros (5 %) queda por encima de 0,60; dos (10 %) por encima de 0,55.
        chosen = train.select_file_threshold(
            labels, np.array([0.9, 0.595] + [0.1] * 18 + [0.7, 0.2])
        )
        self.assertEqual(chosen["threshold"], 0.6)
        self.assertEqual(chosen["false_positive_rate"], 0.05)
        self.assertEqual(chosen["recall_vulnerable"], 0.5)


class SafeProjectTests(unittest.TestCase):
    def test_assumed_safe_rows_are_only_used_for_training(self):
        data = load_dataset(ROOT / "data/vulnerabilities.csv")
        rows = data[data["provenance"] == SAFE_PROJECTS_PROVENANCE]
        self.assertGreaterEqual(len(rows), 300)
        self.assertEqual(set(rows["label"]), {"safe"})
        splits = load_or_create_splits(data, ROOT / "data/splits.csv").set_index("record_id")
        self.assertEqual(set(splits.loc[rows["record_id"], "split"]), {"train"})


if __name__ == "__main__":
    unittest.main()
