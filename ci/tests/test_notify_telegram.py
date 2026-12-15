import io
import json
import sys
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest.mock import MagicMock, Mock
from urllib.error import HTTPError
from urllib.parse import parse_qs

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from notify_telegram import build_message, send_notification  # noqa: E402


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def fixture(name):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


class TelegramNotifierTests(unittest.TestCase):
    def test_blocked_requests_notification(self):
        response = MagicMock(status=200)
        response.__enter__.return_value = response
        opener = Mock(return_value=response)
        self.assertTrue(send_notification(fixture("analysis-blocked.json"), "test-token", "-1", opener=opener))
        opener.assert_called_once()
        form = parse_qs(opener.call_args.args[0].data.decode())
        self.assertEqual(["-1"], form["chat_id"])

    def test_error_requests_notification(self):
        response = MagicMock(status=200)
        response.__enter__.return_value = response
        opener = Mock(return_value=response)
        self.assertTrue(send_notification(fixture("analysis-error.json"), "test-token", "-1", opener=opener))
        opener.assert_called_once()
        self.assertIn("ERROR", parse_qs(opener.call_args.args[0].data.decode())["text"][0])

    def test_approved_does_not_send(self):
        opener = Mock()
        self.assertFalse(send_notification(fixture("analysis-approved.json"), "test-token", "-1", opener=opener))
        opener.assert_not_called()

    def test_message_never_contains_evidence_excerpt(self):
        report = fixture("analysis-blocked.json")
        excerpts = [item["evidence"]["line_excerpt"] for item in report["findings"] if "line_excerpt" in item.get("evidence", {})]
        message = build_message(report)
        for excerpt in excerpts:
            self.assertNotIn(excerpt, message)
        self.assertIn("Affected microservices: orders, users", message)

    def test_http_error_is_warning_and_token_is_never_logged(self):
        token = "never-log-this-token"

        def fail(request, timeout):
            raise HTTPError(request.full_url, 503, "unavailable", {}, None)

        captured = io.StringIO()
        with redirect_stderr(captured):
            self.assertFalse(send_notification(fixture("analysis-error.json"), token, "-1", opener=fail))
        self.assertIn("warning", captured.getvalue())
        self.assertNotIn(token, captured.getvalue())


if __name__ == "__main__":
    unittest.main()
