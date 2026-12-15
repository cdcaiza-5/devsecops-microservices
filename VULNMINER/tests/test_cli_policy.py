"""Códigos de salida (tabla 1), reporte del contrato 3 y exclusiones de la CLI."""
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
sys.path.insert(0, str(ROOT / "src"))

from vulnminer.cli import main as cli_main
from vulnminer.policy import apply_policy, is_blocking
from vulnminer.scanner import IgnoreRules, iter_files, scan

DEMO = ROOT / "examples/demo-microservices"
MODEL = ROOT / "models/vulnminer.joblib"
FIXTURES = REPO / "ci/fixtures"
RUN_ARGS = [
    "--repository", "owner/repo",
    "--commit", "0123456789abcdef",
    "--run-url", "https://github.com/owner/repo/actions/runs/1",
    "--pr-number", "7",
    "--author", "developer01",
    "--pr-title", "Prueba",
    "--source-branch", "feature/prueba",
    "--target-branch", "dev",
]


def run_cli(*args: str, env: dict | None = None) -> tuple[int, str]:
    stderr = io.StringIO()
    environment = {key: value for key, value in os.environ.items() if key != "VULNMINER_MODEL"}
    environment.update(env or {})
    with patch.dict(os.environ, environment, clear=True), redirect_stdout(io.StringIO()), \
            redirect_stderr(stderr):
        code = cli_main(["scan", *args])
    return code, stderr.getvalue()


def read_report(output: Path) -> dict:
    return json.loads((output / "analysis.json").read_text(encoding="utf-8"))


class ExitCodeTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.output = Path(self.temporary.name) / "reportes"

    def tearDown(self):
        self.temporary.cleanup()

    def test_blocking_findings_exit_1(self):
        code, _ = run_cli(
            str(DEMO), "--files", "api-gateway/src/proxy.js", "--model", str(MODEL),
            "--format", "json", "--output", str(self.output), *RUN_ARGS,
        )
        report = read_report(self.output)
        self.assertEqual(code, 1)
        self.assertEqual(report["result"]["status"], "blocked")
        self.assertEqual(report["result"]["exit_code"], 1)
        self.assertEqual(report["result"]["policy"], "severity >= medium")
        self.assertIsNone(report["result"]["error"])
        self.assertEqual(
            report["result"]["blocking_findings"],
            sum(item["blocking"] for item in report["findings"]),
        )
        self.assertGreater(report["result"]["blocking_findings"], 0)
        self.assertEqual(report["repository"], "owner/repo")
        self.assertEqual(report["commit"], "0123456789abcdef")
        self.assertEqual(report["pr"]["source"], "feature/prueba")
        self.assertEqual(report["pr"]["target"], "dev")

    def test_findings_below_threshold_exit_0(self):
        code, _ = run_cli(
            str(DEMO), "--files", "api-gateway/src/proxy.js", "--model", str(MODEL),
            "--format", "json", "--output", str(self.output), "--fail-on-severity", "none",
        )
        report = read_report(self.output)
        self.assertEqual(code, 0)
        self.assertGreater(report["summary"]["potential_findings"], 0)
        self.assertEqual(report["result"]["status"], "approved")
        self.assertEqual(report["result"]["blocking_findings"], 0)
        self.assertFalse(any(item["blocking"] for item in report["findings"]))

    def test_no_files_exit_0(self):
        code, _ = run_cli(
            str(DEMO), "--files", "--model", str(MODEL), "--format", "json,md",
            "--output", str(self.output),
        )
        self.assertEqual(code, 0)
        self.assertEqual(read_report(self.output)["result"]["status"], "approved")
        markdown = (self.output / "analysis.md").read_text(encoding="utf-8")
        self.assertIn("**Resultado: aprobado.**", markdown)

    def assert_error_report(self, code: int, stderr: str, reason: str) -> dict:
        self.assertEqual(code, 2)
        self.assertIn(reason, stderr)
        report = read_report(self.output)
        self.assertEqual(report["result"]["status"], "error")
        self.assertEqual(report["result"]["exit_code"], 2)
        self.assertIn(reason, report["result"]["error"])
        self.assertEqual(report["findings"], [])
        return report

    def test_configured_model_that_does_not_exist_is_an_error(self):
        missing = Path(self.temporary.name) / "no-existe.joblib"
        code, stderr = run_cli(
            str(DEMO), "--format", "json,html,md", "--output", str(self.output), *RUN_ARGS,
            env={"VULNMINER_MODEL": str(missing)},
        )
        report = self.assert_error_report(code, stderr, "Modelo entrenado no encontrado")
        self.assertEqual(report["pr"]["target"], "dev")
        self.assertEqual(report["run_url"], "https://github.com/owner/repo/actions/runs/1")
        markdown = (self.output / "analysis.md").read_text(encoding="utf-8")
        self.assertIn("**Resultado: error.**", markdown)
        self.assertIn("Resultado: error", (self.output / "analysis.html").read_text("utf-8"))

    def test_empty_model_is_an_error(self):
        empty = Path(self.temporary.name) / "vulnminer.joblib"
        empty.write_bytes(b"")
        code, stderr = run_cli(
            str(DEMO), "--model", str(empty), "--format", "json", "--output", str(self.output),
        )
        self.assert_error_report(code, stderr, "archivo vacío o dañado")

    def test_model_that_is_not_a_bundle_is_an_error(self):
        import joblib

        other = Path(self.temporary.name) / "otro.joblib"
        joblib.dump({"binary_model": None}, other)
        code, stderr = run_cli(
            str(DEMO), "--model", str(other), "--format", "json", "--output", str(self.output),
        )
        self.assert_error_report(code, stderr, "no es un bundle de VULNMINER válido")

    def test_invalid_format_is_an_error(self):
        code, stderr = run_cli(
            str(DEMO), "--model", str(MODEL), "--format", "json,pdf", "--output", str(self.output),
        )
        self.assert_error_report(code, stderr, "Formatos no válidos: pdf")

    def test_unknown_base_ref_is_an_error(self):
        code, stderr = run_cli(
            str(ROOT), "--changed-only", "--base-ref", "refs/no-existe", "--model", str(MODEL),
            "--format", "json", "--output", str(self.output),
        )
        self.assert_error_report(code, stderr, "No se pudieron obtener los archivos modificados")

    def test_usage_error_exits_2(self):
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as raised:
            cli_main(["scan", str(DEMO), "--fail-on-severity", "critical"])
        self.assertEqual(raised.exception.code, 2)


class PolicyTests(unittest.TestCase):
    def test_threshold_levels(self):
        self.assertFalse(is_blocking("low", "medium"))
        self.assertTrue(is_blocking("medium", "medium"))
        self.assertTrue(is_blocking("high", "medium"))
        self.assertTrue(is_blocking("low", "low"))
        self.assertFalse(is_blocking("medium", "high"))
        self.assertFalse(is_blocking("high", "none"))
        self.assertTrue(is_blocking("desconocida", "high"))

    def test_result_follows_summary_and_findings_stay_last(self):
        report = {"tool": "VULNMINER", "summary": {}, "findings": [{"severity_estimate": "low"}]}
        result = apply_policy(report, "medium", {"repository": "o/r"})
        self.assertEqual(list(result), ["tool", "repository", "summary", "result", "findings"])
        self.assertEqual(result["result"]["status"], "approved")
        self.assertFalse(result["findings"][0]["blocking"])


@unittest.skipUnless(FIXTURES.is_dir(), "ci/fixtures no está disponible fuera del repositorio")
class ContractTests(unittest.TestCase):
    """analysis.json tiene al menos los campos de ci/fixtures/analysis-*.json."""

    def fixture(self, name: str) -> dict:
        return json.loads((FIXTURES / f"analysis-{name}.json").read_text(encoding="utf-8"))

    def assert_has_fields(self, expected: dict, actual: dict) -> None:
        self.assertTrue(set(expected) <= set(actual), set(expected) - set(actual))
        for key in ("pr", "summary", "result"):
            self.assertTrue(set(expected[key]) <= set(actual[key]), (key, set(expected[key]) - set(actual[key])))
        for finding in expected["findings"]:
            for produced in actual["findings"]:
                self.assertTrue(set(finding) <= set(produced), set(finding) - set(produced))

    def test_blocked_and_approved_reports(self):
        with tempfile.TemporaryDirectory() as temporary:
            for name, threshold in (("blocked", "medium"), ("approved", "none")):
                output = Path(temporary) / name
                code, _ = run_cli(
                    str(DEMO), "--files", "api-gateway/src/proxy.js", "--model", str(MODEL),
                    "--format", "json", "--output", str(output), "--fail-on-severity", threshold,
                    *RUN_ARGS,
                )
                expected = self.fixture(name)
                actual = read_report(output)
                self.assertEqual(code, expected["result"]["exit_code"])
                self.assertEqual(actual["result"]["status"], expected["result"]["status"])
                self.assert_has_fields(expected, actual)

    def test_error_report(self):
        with tempfile.TemporaryDirectory() as temporary:
            empty = Path(temporary) / "vulnminer.joblib"
            empty.write_bytes(b"")
            output = Path(temporary) / "error"
            code, _ = run_cli(
                str(DEMO), "--model", str(empty), "--format", "json", "--output", str(output),
                *RUN_ARGS,
            )
            expected = self.fixture("error")
            actual = read_report(output)
            self.assertEqual(code, expected["result"]["exit_code"])
            self.assertEqual(actual["result"]["status"], "error")
            self.assert_has_fields(expected, actual)


class IgnoreTests(unittest.TestCase):
    def test_gitignore_style_patterns(self):
        rules = IgnoreRules(["# comentario", "", "tests/", "*.spec.ts", "/web/", "/a/seed*.py", "!keep.spec.ts"])
        self.assertTrue(rules.matches("tests/test_x.py"))
        self.assertTrue(rules.matches("svc/src/tests/deep/x.py"))
        self.assertFalse(rules.matches("svc/tests"))  # tests/ solo aplica a directorios
        self.assertTrue(rules.matches("svc/tests", is_dir=True))
        self.assertTrue(rules.matches("svc/src/app.spec.ts"))
        self.assertFalse(rules.matches("svc/src/keep.spec.ts"))
        self.assertTrue(rules.matches("web/src/App.tsx"))
        self.assertFalse(rules.matches("svc/web/App.tsx"))
        self.assertTrue(rules.matches("a/seed_users.py"))
        self.assertFalse(rules.matches("b/a/seed_users.py"))
        self.assertFalse(rules.matches("svc/src/app.ts"))

    def test_scan_skips_ignored_paths(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "svc/tests").mkdir(parents=True)
            (root / "svc/app.py").write_text("x = 1\n", encoding="utf-8")
            (root / "svc/tests/test_app.py").write_text("x = 2\n", encoding="utf-8")
            (root / ".vulnminerignore").write_text("tests/\n", encoding="utf-8")
            walked = {path.relative_to(root).as_posix() for path in iter_files(root, ignore=IgnoreRules.load(root))}
            self.assertEqual(walked, {"svc/app.py"})
            report = scan(root, MODEL, only_files=["svc/app.py", "svc/tests/test_app.py"])
            self.assertEqual(report["summary"]["files_analyzed"], 1)

    @unittest.skipUnless((REPO / ".vulnminerignore").is_file(), "fuera del repositorio")
    def test_repository_ignore_file(self):
        rules = IgnoreRules.load(REPO)
        for path in (
            "order/src/test/java/ec/edu/espe/order/it/OrderQueryIT.java",
            "order/src/test/resources/application.yaml",
            "ms-users-nestjs/src/auth/auth.service.spec.ts",
            "ms-users-nestjs/test/app.e2e-spec.ts",
            "api-gateway/tests/rate-limit.integration.test.mjs",
            "product-service/tests/test_product_integrity.py",
            "scripts/smoke-test.sh",
            "ms-users-nestjs/src/database/seed-pedidos.ts",
            "product-service/app/db/seed.py",
            "scripts/seed.mjs",
            "sakai-react/src/app/page.tsx",
            "ci/fixtures/analysis-blocked.json",
            "VULNMINER/examples/demo-microservices/api-gateway/src/proxy.js",
        ):
            self.assertTrue(rules.matches(path), path)
        for path in (
            "ms-users-nestjs/src/users/users.service.ts",
            "order/src/main/java/ec/edu/espe/order/service/impl/OrderServiceImpl.java",
            "product-service/app/main.py",
            "api-gateway/routes.yml",
            "scripts/setup-local-tls.mjs",
            "compose.yaml",
        ):
            self.assertFalse(rules.matches(path), path)


if __name__ == "__main__":
    unittest.main()
