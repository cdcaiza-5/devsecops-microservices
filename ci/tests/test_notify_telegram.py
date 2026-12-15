import io
import json
import sys
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest.mock import MagicMock, Mock
from urllib.parse import parse_qs

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from notify_telegram import build_message, send_notification  # noqa: E402


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def fixture(name):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


class TelegramNotifierTests(unittest.TestCase):
    def test_blocked_requests_notification(self):
        connection = MagicMock()
        connection.getresponse.return_value.status = 200
        factory = Mock(return_value=connection)
        self.assertTrue(send_notification(fixture("analysis-blocked.json"), "test-token", "-1", connection_factory=factory))
        factory.assert_called_once_with("api.telegram.org", timeout=15)
        form = parse_qs(connection.request.call_args.kwargs["body"].decode())
        self.assertEqual(["-1"], form["chat_id"])

    def test_error_requests_notification(self):
        connection = MagicMock()
        connection.getresponse.return_value.status = 200
        factory = Mock(return_value=connection)
        self.assertTrue(send_notification(fixture("analysis-error.json"), "test-token", "-1", connection_factory=factory))
        factory.assert_called_once()
        self.assertIn("ERROR", parse_qs(connection.request.call_args.kwargs["body"].decode())["text"][0])

    def test_approved_does_not_send(self):
        factory = Mock()
        self.assertFalse(send_notification(fixture("analysis-approved.json"), "test-token", "-1", connection_factory=factory))
        factory.assert_not_called()

    def test_message_never_contains_evidence_excerpt(self):
        report = fixture("analysis-blocked.json")
        excerpts = [item["evidence"]["line_excerpt"] for item in report["findings"] if "line_excerpt" in item.get("evidence", {})]
        message = build_message(report)
        for excerpt in excerpts:
            self.assertNotIn(excerpt, message)
        self.assertIn("Affected microservices: orders, users", message)

    def test_http_error_is_warning_and_token_is_never_logged(self):
        token = "never-log-this-token"

        def fail(*args, **kwargs):
            raise OSError("unavailable")

        captured = io.StringIO()
        with redirect_stderr(captured):
            self.assertFalse(send_notification(fixture("analysis-error.json"), token, "-1", connection_factory=Mock(side_effect=fail)))
        self.assertIn("warning", captured.getvalue())
        self.assertNotIn(token, captured.getvalue())


if __name__ == "__main__":
    unittest.main()
