import copy
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest.mock import MagicMock, Mock, patch
from urllib.parse import parse_qs

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from notify_telegram import (  # noqa: E402
    TELEGRAM_TEXT_BUDGET,
    _utf16_units,
    build_message,
    main,
    send_notification,
)


ROOT = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
REAL_SCAN_REPORT = ROOT / "VULNMINER" / "reports" / "demo-scan" / "analysis.json"


def fixture(name):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def rich_blocked_report():
    """Use VULNMINER's generated demo report plus the real policy result envelope."""
    report = json.loads(REAL_SCAN_REPORT.read_text(encoding="utf-8"))
    report["repository"] = "cdcaiza-5/devsecops-microservices"
    report["commit"] = "c" * 40
    report["run_url"] = "https://github.com/cdcaiza-5/devsecops-microservices/actions/runs/1000000001"
    report["pr"].update(
        {
            "number": "123",
            "author": "developer01",
            "title": "Fixture de reporte rico",
            "source": "feature/report-fixture",
            "target": "dev",
        }
    )
    blocking = sum(
        item.get("severity_estimate") in {"medium", "high"}
        for item in report["findings"]
    )
    report["result"] = {
        "status": "blocked" if blocking else "approved",
        "exit_code": 1 if blocking else 0,
        "blocking_findings": blocking,
        "policy": "severity >= medium",
        "error": None,
    }
    return report


def fake_connection(*, status=200, body=b'{"ok":true}'):
    connection = MagicMock()
    response = MagicMock()
    response.status = status
    response.read.return_value = body
    connection.getresponse.return_value = response
    return connection


def posted_messages(report, *, metadata=None):
    connection = fake_connection()
    factory = Mock(return_value=connection)
    result = send_notification(
        report,
        "local-test-token",
        "local-test-chat",
        metadata=metadata,
        connection_factory=factory,
    )
    messages = [
        parse_qs(call.kwargs["body"].decode("utf-8"))["text"][0]
        for call in connection.request.call_args_list
    ]
    return result, messages, connection, factory


class TelegramNotifierTests(unittest.TestCase):
    def test_blocked_rich_report_includes_actionable_findings(self):
        report = rich_blocked_report()
        result, messages, _, _ = posted_messages(
            report,
            metadata={
                "repository": "cdcaiza-5/devsecops-microservices",
                "user": "developer01",
                "commit": "c" * 40,
                "pr_number": "123",
                "pr_url": "https://github.com/cdcaiza-5/devsecops-microservices/pull/123",
                "source": "feature/report-fixture",
                "target": "dev",
                "run_id": "1000000001",
                "run_url": "https://github.com/cdcaiza-5/devsecops-microservices/actions/runs/1000000001",
            },
        )
        message = "\n".join(messages)
        self.assertTrue(result)
        self.assertIn("ALERTA DE SEGURIDAD — BLOCKED", message)
        self.assertIn("Ejecución: 1000000001", message)
        self.assertIn("Pull Request: 123", message)
        self.assertIn("feature/report-fixture", message)
        self.assertIn("severity >= medium", message)
        self.assertIn("Distribución por severidad", message)
        self.assertIn("Categoría: OWASP 2025", message)
        self.assertIn("MICROSERVICIO:", message)
        self.assertIn("Archivo:", message)
        self.assertIn("Línea:", message)
        self.assertIn("Problema detectado:", message)
        self.assertIn("Evidencia contextual:", message)
        self.assertIn("Confianza del modelo:", message)
        self.assertIn("Confianza de categoría:", message)
        self.assertIn("Base de severidad:", message)
        self.assertIn("Base de clasificación:", message)
        self.assertIn("Mitigación recomendada:", message)
        self.assertIn("RESUMEN DE ACCIONES RECOMENDADAS", message)
        self.assertIn("Cobertura OWASP", message)
        for finding in report["findings"]:
            excerpt = finding.get("evidence", {}).get("line_excerpt")
            if excerpt:
                self.assertNotIn(excerpt, message)

    def test_real_report_groups_services_and_prioritizes_high_severity(self):
        report = rich_blocked_report()
        messages = build_message(report)
        self.assertIsNotNone(messages)
        text = "\n".join(messages)
        services = {item["name"] for item in report.get("services", [])}
        for service in services:
            self.assertIn(f"MICROSERVICIO: {service}", text)
        self.assertIn("Tecnologías:", text)
        high_position = text.find("· HIGH ·")
        medium_position = text.find("· MEDIUM ·")
        if high_position >= 0 and medium_position >= 0:
            self.assertLess(high_position, medium_position)

    def test_report_severity_counts_match_vulnminer_findings(self):
        report = rich_blocked_report()
        message = "\n".join(build_message(report) or [])
        for severity in {item["severity_estimate"] for item in report["findings"]}:
            expected = sum(item["severity_estimate"] == severity for item in report["findings"])
            self.assertIn(f"{severity}: {expected}", message)

    def test_error_is_diagnostic_and_does_not_claim_vulnerabilities(self):
        report = fixture("analysis-error.json")
        messages = build_message(report)
        self.assertEqual(len(messages), 1)
        text = messages[0]
        self.assertIn("ALERTA DE SEGURIDAD — ERROR", text)
        self.assertIn("no pudo completar el análisis", text)
        self.assertIn("archivo vacío o dañado", text)
        self.assertIn("Microservicio afectado: no determinable", text)
        self.assertIn("Consulta el log completo de GitHub Actions", text)
        self.assertNotIn("VULNERABILIDAD", text)
        self.assertNotIn("0 vulnerabilidades", text)

    def test_error_report_does_not_render_partial_findings_as_confirmed(self):
        report = fixture("analysis-error.json")
        report["findings"] = rich_blocked_report()["findings"][:1]
        text = "\n".join(build_message(report) or [])
        self.assertNotIn("Hallazgo ", text)
        self.assertNotIn("Archivo:", text)

    def test_approved_does_not_build_or_send_notification(self):
        report = fixture("analysis-approved.json")
        factory = Mock()
        self.assertIsNone(build_message(report))
        self.assertFalse(
            send_notification(
                report,
                "local-test-token",
                "local-test-chat",
                connection_factory=factory,
            )
        )
        factory.assert_not_called()

    def test_absent_optional_fields_are_omitted_without_failure(self):
        report = {
            "result": {"status": "blocked", "blocking_findings": 1},
            "summary": {"potential_findings": 1},
            "findings": [{"blocking": True, "severity_estimate": "high"}],
        }
        text = "\n".join(build_message(report) or [])
        self.assertIn("ALERTA DE SEGURIDAD — BLOCKED", text)
        self.assertIn("Hallazgos bloqueantes: 1", text)
        self.assertNotIn("Archivo:", text)

    def test_bidi_controls_are_visible_markers_not_direction_overrides(self):
        report = copy.deepcopy(fixture("analysis-blocked.json"))
        report["findings"][0]["problem"] = "SQL\u202e(no mostrar clave)"
        text = "\n".join(build_message(report) or [])
        self.assertIn("[U+202E]", text)
        self.assertNotIn("\u202e", text)
        self.assertIn("SQL", text)
        self.assertIn("no mostrar clave", text)

    def test_status_severity_and_location_values_are_validated(self):
        report = copy.deepcopy(fixture("analysis-blocked.json"))
        finding = report["findings"][0]
        finding["severity_estimate"] = "critical\u202e"
        finding["status"] = "approved\nFAKE"
        finding["file"] = "../../secrets.txt"
        finding["line"] = -42
        text = "\n".join(build_message(report) or [])
        self.assertNotIn("CRITICAL", text)
        self.assertNotIn("Estado del hallazgo: approved", text)
        self.assertNotIn("Archivo: ../../secrets.txt", text)
        self.assertNotIn("Línea: -42", text)

    def test_legitimate_relative_file_path_and_line_are_preserved(self):
        report = copy.deepcopy(fixture("analysis-blocked.json"))
        finding = report["findings"][0]
        finding["file"] = "orders/src/main/java/ec/edu/OrderService.java"
        finding["line"] = 297
        text = "\n".join(build_message(report) or [])
        self.assertIn("Archivo: orders/src/main/java/ec/edu/OrderService.java", text)
        self.assertIn("Línea: 297", text)

    def test_line_excerpt_and_source_fragments_never_leave_report(self):
        report = fixture("analysis-blocked.json")
        excerpts = [
            finding["evidence"]["line_excerpt"]
            for finding in report["findings"]
            if finding.get("evidence", {}).get("line_excerpt")
        ]
        text = "\n".join(build_message(report) or [])
        for excerpt in excerpts:
            self.assertNotIn(excerpt, text)

    def test_secret_patterns_and_email_are_redacted_in_allowlisted_fields(self):
        report = copy.deepcopy(fixture("analysis-blocked.json"))
        report["findings"][0]["problem"] = (
            "password=top-secret-value api_key: 'another-secret' "
            "Bearer bearer-secret-value alice@example.org "
            "123456:ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghi "
            "ghp_abcdefghijklmnopqrstuvwxyz1234567890"
        )
        text = "\n".join(build_message(report) or [])
        for secret in (
            "top-secret-value",
            "another-secret",
            "bearer-secret-value",
            "alice@example.org",
            "123456:ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghi",
            "ghp_abcdefghijklmnopqrstuvwxyz1234567890",
        ):
            self.assertNotIn(secret, text)
        self.assertIn("[REDACTADO]", text)
        self.assertIn("[correo omitido]", text)

    def test_error_secret_values_are_redacted(self):
        report = fixture("analysis-error.json")
        report["result"]["error"] = "HTTP auth failed: token=do-not-send-this-value"
        text = "\n".join(build_message(report) or [])
        self.assertNotIn("do-not-send-this-value", text)
        self.assertIn("token=[REDACTADO]", text)

    def test_telegram_plain_text_keeps_special_characters_without_parse_mode(self):
        report = fixture("analysis-blocked.json")
        report["findings"][0]["problem"] = "Descripción: <input> & 'SQL' `payload` | *tag*\nsegunda línea"
        messages = build_message(report)
        self.assertIn("<input> & 'SQL' `payload` | *tag* segunda línea", "\n".join(messages))
        result, _, connection, _ = posted_messages(report)
        self.assertTrue(result)
        self.assertNotIn("parse_mode", connection.request.call_args.kwargs["body"].decode())

    def test_long_findings_are_split_without_truncation_and_with_part_ids(self):
        report = fixture("analysis-blocked.json")
        prefix = "X" * 5000
        suffix = "Y" * 5000
        report["findings"][0]["problem"] = prefix + "💥" + suffix
        messages = build_message(report)
        self.assertGreater(len(messages), 1)
        self.assertTrue(all(_utf16_units(message) <= TELEGRAM_TEXT_BUDGET for message in messages))
        joined = "\n".join(messages)
        self.assertEqual(joined.count("X"), 5000)
        self.assertEqual(joined.count("Y"), 5000)
        self.assertIn("Parte 1/", joined)
        self.assertIn("(continuación)", joined)

    def test_every_message_repeats_pr_and_execution_context(self):
        report = fixture("analysis-blocked.json")
        report["findings"][0]["problem"] = "long-finding " + ("diagnostic " * 1000)
        messages = build_message(
            report,
            metadata={
                "repository": "cdcaiza-5/devsecops-microservices",
                "pr_number": "77",
                "pr_url": "https://github.com/cdcaiza-5/devsecops-microservices/pull/77",
                "run_id": "987654321",
                "run_url": "https://github.com/cdcaiza-5/devsecops-microservices/actions/runs/987654321",
            },
        )
        self.assertGreater(len(messages), 1)
        for index, message in enumerate(messages, 1):
            self.assertIn("Pull Request: 77", message)
            self.assertIn("Ejecución: 987654321", message)
            self.assertIn(f"Parte {index}/{len(messages)}", message)

    def test_all_parts_are_posted_and_api_success_is_checked(self):
        report = fixture("analysis-blocked.json")
        messages = build_message(report)
        connections = [fake_connection() for _ in messages]
        factory = Mock(side_effect=connections)
        self.assertTrue(
            send_notification(
                report,
                "local-test-token",
                "local-test-chat",
                connection_factory=factory,
            )
        )
        self.assertEqual(factory.call_count, len(messages))
        self.assertTrue(all(connection.request.called for connection in connections))

    def test_http_failure_warns_and_never_logs_credentials(self):
        token = "never-log-this-token"

        def fail(*args, **kwargs):
            raise OSError(f"failed at /bot{token}/sendMessage")

        captured = io.StringIO()
        with redirect_stderr(captured):
            result = send_notification(
                fixture("analysis-error.json"),
                token,
                "local-test-chat",
                connection_factory=Mock(side_effect=fail),
            )
        self.assertFalse(result)
        self.assertIn("warning", captured.getvalue())
        self.assertNotIn(token, captured.getvalue())

    def test_http_error_and_telegram_api_rejection_are_nonfatal_warnings(self):
        for connection in (
            fake_connection(status=503),
            fake_connection(body=b'{"ok":false,"description":"bad token"}'),
            fake_connection(body=b"not-json"),
        ):
            with self.subTest(connection=connection):
                captured = io.StringIO()
                with redirect_stderr(captured):
                    result = send_notification(
                        fixture("analysis-error.json"),
                        "local-test-token",
                        "local-test-chat",
                        connection_factory=Mock(return_value=connection),
                    )
                self.assertFalse(result)
                self.assertIn("warning", captured.getvalue())
                self.assertNotIn("bad token", captured.getvalue())

    def test_main_keeps_pipeline_exit_success_when_telegram_fails(self):
        with tempfile.TemporaryDirectory() as temporary:
            report_path = Path(temporary) / "analysis.json"
            report_path.write_text(json.dumps(fixture("analysis-error.json")), encoding="utf-8")
            captured = io.StringIO()
            with (
                patch("sys.argv", ["notify_telegram.py", "--report", str(report_path)]),
                patch.dict(
                    "os.environ",
                    {"TELEGRAM_BOT_TOKEN": "local-test-token", "TELEGRAM_CHAT_ID": "local-test-chat"},
                    clear=True,
                ),
                patch("notify_telegram.send_notification", return_value=False),
                redirect_stderr(captured),
            ):
                self.assertEqual(main(), 0)


if __name__ == "__main__":
    unittest.main()
