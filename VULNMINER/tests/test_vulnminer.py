import io
import json
import os
import subprocess
import tempfile
from contextlib import redirect_stdout
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import pandas as pd

from vulnminer.catalog import API_2023, API_CWE, OWASP_2025
from vulnminer.cli import changed_files, main as cli_main
from vulnminer.scanner import (
    _compose_mapping,
    _consistent_categories,
    detection_technologies,
    evidence_for,
    language,
    resolve_service,
    scan,
    write_reports,
)


class VULNMINERTests(unittest.TestCase):
    def test_full_catalogs(self):
        self.assertEqual(len(OWASP_2025), 10)
        self.assertEqual(len(API_2023), 10)

    def test_sample_minimums_multilanguage_and_traceability(self):
        data = pd.read_csv(ROOT / "data/vulnerabilities.csv")
        self.assertGreaterEqual(len(data), 500)
        self.assertGreaterEqual((data.label == "safe").sum(), 100)
        self.assertTrue(data.synthetic.notna().all())
        non_synth = data[~data.synthetic.astype(str).str.lower().isin(["true", "1"])]
        lang_counts = non_synth["language"].value_counts()
        substantial_langs = [lang for lang, n in lang_counts.items() if lang in {"Java", "Python", "JavaScript", "TypeScript"} and n >= 50]
        self.assertGreaterEqual(len(substantial_langs), 2)

    def test_evaluated_coverage_meets_pdf_minimums(self):
        assessment = json.loads((ROOT / "reports/assessment.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(assessment["evaluated_owasp"]), 5)
        self.assertGreaterEqual(len(assessment["evaluated_api"]), 4)
        self.assertEqual(
            set(assessment["evaluated_owasp"]) | set(assessment["not_evaluated_owasp"]),
            set(OWASP_2025),
        )
        self.assertEqual(
            set(assessment["evaluated_api"]) | set(assessment["not_evaluated_api"]),
            set(API_2023),
        )
        self.assertGreaterEqual(len(assessment["comparison"]), 2)
        self.assertGreaterEqual(len(assessment["owasp_comparison"]), 2)
        self.assertGreaterEqual(len(assessment["api_comparison"]), 2)
        self.assertTrue((ROOT / "reports/model_comparison.csv").is_file())

    def test_evidence_reports_line_and_cwe(self):
        code = "def get():\n    return os.system(request.args['cmd'])\n"
        evidence = evidence_for(code)
        self.assertIsNotNone(evidence)
        self.assertEqual(evidence[0], 2)
        self.assertEqual(evidence[2], 78)

    def test_demo_scan_finds_services_and_candidates(self):
        report = scan(ROOT / "examples/demo-microservices", ROOT / "models/vulnminer.joblib")
        self.assertGreaterEqual(report["summary"]["microservices"], 5)
        self.assertGreaterEqual(report["summary"]["files_analyzed"], 10)
        self.assertGreater(report["summary"]["potential_findings"], 0)
        self.assertIn("category_coverage", report)
        self.assertIn("services", report)
        demonstrated = report["summary"]["categories_demonstrated"]
        self.assertGreaterEqual(len(demonstrated["owasp_top10_2025"]), 5)
        self.assertGreaterEqual(len(demonstrated["owasp_api_2023"]), 4)
        self.assertTrue(
            all(
                item["status"].endswith("review_required")
                or item["status"] == "requires_manual_review"
                for item in report["findings"]
            )
        )

    def test_framework_column_and_language_extension_coverage(self):
        data = pd.read_csv(ROOT / "data/vulnerabilities.csv")
        self.assertIn("framework", data.columns)
        self.assertGreaterEqual(data["language"].nunique(), 10)
        for expected in ("Go", "Ruby", "PHP", "C#", "Kotlin", "Scala", "Bash", "Terraform"):
            self.assertIn(expected, set(data["language"]))
        for expected in ("Flask", "Express", "Spring Boot", "Next.js"):
            self.assertIn(expected, set(data["framework"]))
        self.assertGreater((data["framework"] == "Next.js").sum(), 0)

    def test_language_mapping_for_new_extensions(self):
        self.assertEqual(language(Path("main.go")), "Go")
        self.assertEqual(language(Path("app.rb")), "Ruby")
        self.assertEqual(language(Path("index.php")), "PHP")
        self.assertEqual(language(Path("Program.cs")), "C#")
        self.assertEqual(language(Path("Main.kt")), "Kotlin")
        self.assertEqual(language(Path("main.rs")), "Rust")
        self.assertEqual(language(Path("main.tf")), "Terraform")

    def test_new_sources_cover_c_cpp_rust_and_public_frameworks(self):
        data = pd.read_csv(ROOT / "data/vulnerabilities.csv")
        sources = set(data["provenance"])
        self.assertIn("Juliet Test Suite 1.3", sources)
        self.assertIn("Public framework examples", sources)
        languages = set(data["language"])
        for expected in ("C", "C++", "Rust"):
            self.assertIn(expected, languages)
        self.assertGreaterEqual((data["language"] == "C").sum(), 100)
        self.assertGreaterEqual((data["language"] == "C++").sum(), 100)
        self.assertGreaterEqual((data["language"] == "Rust").sum(), 10)
        self.assertEqual(
            set(data.loc[data["provenance"] == "Juliet Test Suite 1.3", "language"]),
            {"C", "C++"},
        )

    def test_validation_policy_statuses_and_intervals(self):
        coverage = pd.read_csv(ROOT / "reports/coverage_languages.csv")
        indexed = coverage.set_index("language")
        for column in ("test_f1_macro", "f1_ci95_low", "f1_ci95_high", "validation_status"):
            self.assertIn(column, coverage.columns)
        self.assertEqual(indexed.loc["Java", "validation_status"], "validated")
        self.assertEqual(indexed.loc["C", "validation_status"], "validated")
        self.assertEqual(indexed.loc["C++", "validation_status"], "validated")
        self.assertEqual(indexed.loc["C#", "validation_status"], "low support")
        self.assertEqual(indexed.loc["Terraform", "validation_status"], "insufficient performance")
        self.assertEqual(indexed.loc["Rust", "validation_status"], "not validated")
        self.assertEqual(indexed.loc["TypeScript", "validation_status"], "not validated")

    def test_lockfiles_do_not_emit_dependency_line_findings(self):
        from vulnminer.scanner import evidences_for

        lock_line = (
            '"resolved": "https://registry.npmjs.org/@angular/core/-/core-19.0.0.tgz"'
        )
        self.assertEqual(evidences_for(lock_line, Path("package-lock.json")), [])
        self.assertEqual(evidences_for(lock_line, Path("yarn.lock")), [])
        self.assertTrue(evidences_for(lock_line, Path("requirements.txt")))

    def test_scan_only_changed_files(self):
        report = scan(
            ROOT / "examples/demo-microservices",
            ROOT / "models/vulnminer.joblib",
            only_files=[
                "api-gateway/src/proxy.js",
                "auth-service/src/auth.js",
            ],
        )
        self.assertEqual(report["summary"]["files_analyzed"], 2)
        self.assertGreater(report["summary"]["potential_findings"], 0)

    def test_scan_empty_changed_file_list_scans_nothing(self):
        report = scan(
            ROOT / "examples/demo-microservices",
            ROOT / "models/vulnminer.joblib",
            only_files=[],
        )
        self.assertEqual(report["summary"]["files_analyzed"], 0)
        self.assertEqual(report["summary"]["potential_findings"], 0)

    def test_markdown_pr_report_contains_author_and_fragments(self):
        report = scan(
            ROOT / "examples/demo-microservices",
            ROOT / "models/vulnminer.joblib",
            only_files=["api-gateway/src/proxy.js"],
            pr_metadata={"author": "alice", "number": "7", "title": "Prueba"},
        )
        with tempfile.TemporaryDirectory() as temporary:
            paths = write_reports(report, Path(temporary), {"json", "markdown"})
            markdown = (Path(temporary) / "analysis.md").read_text(encoding="utf-8")
        self.assertEqual(len(paths), 2)
        self.assertTrue(markdown.startswith("<!-- vulnminer-pr-comment -->"))
        self.assertIn("La solicitud/PR de @alice ha sido analizada.", markdown)
        self.assertIn("Evidencia", markdown)
        self.assertIn("CWE", markdown)
        self.assertIn("Recomendación", markdown)

    def test_report_contains_mandatory_fields_and_html_columns(self):
        report = scan(ROOT / "examples/demo-microservices", ROOT / "models/vulnminer.joblib")
        required = {
            "id",
            "microservice",
            "file",
            "line",
            "problem",
            "evidence",
            "owasp_top10_2025",
            "owasp_api_2023",
            "cwe",
            "confidence",
            "severity_estimate",
            "severity_basis",
            "recommendations",
            "status",
        }
        for finding in report["findings"]:
            self.assertTrue(required.issubset(finding))
            self.assertTrue(finding["problem"])
            self.assertIn("description", finding["evidence"])
        with tempfile.TemporaryDirectory() as temporary:
            paths = write_reports(report, Path(temporary), {"json", "html"})
            self.assertEqual(len(paths), 2)
            html_text = (Path(temporary) / "analysis.html").read_text(encoding="utf-8")
            payload = json.loads(
                (Path(temporary) / "analysis.json").read_text(encoding="utf-8")
            )
        for header in ("Problema", "CWE", "Severidad y base", "Estado"):
            self.assertIn(header, html_text)
        self.assertIn("Categorías demostradas", html_text)
        self.assertEqual(payload["summary"]["potential_findings"], len(payload["findings"]))

    def test_compose_services_map_to_names_and_root_is_not_a_service(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for service in ("api-gateway", "user-service"):
                directory = root / service
                directory.mkdir()
                (directory / "package.json").write_text(
                    json.dumps({"name": service}), encoding="utf-8"
                )
            (root / "docker-compose.yml").write_text(
                "services:\n"
                "  gateway:\n"
                "    build: ./api-gateway\n"
                "  users:\n"
                "    build: ./user-service\n",
                encoding="utf-8",
            )
            mapping = _compose_mapping(root)
            self.assertEqual(mapping[str((root / "api-gateway").resolve())], "gateway")
            name, directory = resolve_service(
                root / "api-gateway/src/proxy.js", root, mapping
            )
            self.assertEqual(name, "gateway")
            self.assertEqual(directory, (root / "api-gateway").resolve())
            name, _ = resolve_service(root / "docker-compose.yml", root, mapping)
            self.assertIsNone(name)

    def test_technology_detection_reads_manifests_and_dockerfile(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "package.json").write_text(
                json.dumps(
                    {
                        "dependencies": {
                            "@nestjs/core": "^10.0.0",
                            "typescript": "^5.0.0",
                        }
                    }
                ),
                encoding="utf-8",
            )
            (root / "Dockerfile").write_text("FROM node:20 AS build\n", encoding="utf-8")
            technologies = detection_technologies(root)
            self.assertIn("NestJS", technologies)
            self.assertIn("Node.js", technologies)
            self.assertIn("TypeScript", technologies)

    def test_cwe_consistency_removes_unrelated_categories(self):
        items = [{"code": "API7:2023"}, {"code": "API2:2023"}]
        filtered = _consistent_categories(items, 798, API_CWE, "api")
        self.assertEqual([item["code"] for item in filtered], ["API2:2023"])

    def test_changed_files_uses_target_root_and_relative_subdir(self):
        def run_git(repo: Path, *args: str) -> None:
            env = os.environ.copy()
            for name in tuple(env):
                if name.startswith("GIT_CONFIG_"):
                    env.pop(name)
            subprocess.run(
                ["git", *args],
                cwd=repo,
                env=env,
                check=True,
                capture_output=True,
                text=True,
            )

        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary) / "target-repo"
            service_dir = repo / "service-a"
            other_dir = repo / "service-b"
            service_dir.mkdir(parents=True)
            other_dir.mkdir(parents=True)

            run_git(repo, "init", "-b", "main")
            run_git(repo, "config", "user.name", "Test User")
            run_git(repo, "config", "user.email", "test@example.com")

            (service_dir / "safe.py").write_text("def ok():\n    return 1\n", encoding="utf-8")
            (other_dir / "other.py").write_text("def other():\n    return 2\n", encoding="utf-8")
            run_git(repo, "add", ".")
            run_git(repo, "commit", "-m", "initial")

            run_git(repo, "checkout", "-b", "feature")
            demo_snippet = (
                ROOT / "examples/demo-microservices/api-gateway/src/proxy.js"
            ).read_text(encoding="utf-8")
            (service_dir / "proxy.js").write_text(demo_snippet, encoding="utf-8")
            (other_dir / "other.py").write_text("def other():\n    return 3\n", encoding="utf-8")
            run_git(repo, "add", ".")
            run_git(repo, "commit", "-m", "add changes")

            # Keep all Git subprocesses in this test isolated from host-injected
            # GIT_CONFIG_COUNT / GIT_CONFIG_VALUE_* variables.
            git_env = {
                name: value
                for name, value in os.environ.items()
                if not name.startswith("GIT_CONFIG_")
            }
            with patch.dict(os.environ, git_env, clear=True):
                self.assertEqual(
                    set(changed_files("main", repo)),
                    {"service-a/proxy.js", "service-b/other.py"},
                )
                self.assertEqual(changed_files("main", service_dir), ["proxy.js"])

                output_dir = Path(temporary) / "reports"
                argv = [
                    "vulnminer",
                    "scan",
                    str(service_dir),
                    "--changed-only",
                    "--base-ref",
                    "main",
                    "--model",
                    str(ROOT / "models/vulnminer.joblib"),
                    "--format",
                    "json",
                    "--output",
                    str(output_dir),
                ]
                with patch.object(sys, "argv", argv), redirect_stdout(io.StringIO()):
                    exit_code = cli_main()

                self.assertEqual(exit_code, 1)
                payload = json.loads((output_dir / "analysis.json").read_text(encoding="utf-8"))
                self.assertEqual(payload["summary"]["files_analyzed"], 1)
                self.assertEqual(
                    {item["file"] for item in payload["findings"]},
                    {"proxy.js"},
                )


if __name__ == "__main__":
    unittest.main()
