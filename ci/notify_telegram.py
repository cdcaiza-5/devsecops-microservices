#!/usr/bin/env python3
"""Send a minimal Telegram alert from a VULNMINER JSON report."""

from __future__ import annotations

import argparse
import http.client
import json
import os
import sys
import urllib.parse
from pathlib import Path
from typing import Any


NOTIFIABLE_STATUSES = {"blocked", "error"}
TELEGRAM_HOST = "api.telegram.org"


def _clean(value: Any, limit: int = 180) -> str:
    """Return bounded, single-line plain text for untrusted report fields."""
    text = " ".join(str(value if value is not None else "—").split())
    return text[:limit]


def _findings_summary(report: dict[str, Any]) -> tuple[int, list[str], list[str], list[str]]:
    findings = report.get("findings")
    if not isinstance(findings, list):
        findings = []

    services = sorted({
        _clean(item.get("microservice"), 80)
        for item in findings
        if isinstance(item, dict) and item.get("microservice")
    })
    categories: set[str] = set()
    severities: set[str] = set()
    for finding in findings:
        if not isinstance(finding, dict):
            continue
        severity = finding.get("severity_estimate")
        if severity:
            severities.add(_clean(severity, 40))
        for standard in ("owasp_top10_2025", "owasp_api_2023"):
            values = finding.get(standard, [])
            if isinstance(values, list):
                for item in values:
                    if isinstance(item, dict):
                        category = item.get("code") or item.get("name")
                        if category:
                            categories.add(_clean(category, 80))

    summary = report.get("summary")
    count = summary.get("potential_findings") if isinstance(summary, dict) else None
    if not isinstance(count, int) or count < 0:
        count = len(findings)
    return count, services, sorted(categories), sorted(severities)


def build_message(
    report: dict[str, Any], *, metadata: dict[str, str] | None = None
) -> str | None:
    """Build an alert only for blocked/error reports; never reads evidence text."""
    result = report.get("result")
    status = result.get("status") if isinstance(result, dict) else None
    if status not in NOTIFIABLE_STATUSES:
        return None

    pr = report.get("pr") if isinstance(report.get("pr"), dict) else {}
    metadata = metadata or {}
    count, services, categories, severities = _findings_summary(report)
    run_url = metadata.get("run_url") or report.get("run_url") or "—"
    lines = [
        f"DevSecOps security analysis: {_clean(status, 20).upper()}",
        f"Repository: {_clean(metadata.get('repository') or report.get('repository'))}",
        f"GitHub user: {_clean(metadata.get('user') or pr.get('author'))}",
        f"Commit: {_clean(metadata.get('commit') or report.get('commit'), 64)}",
        f"Pull request: {_clean(metadata.get('pr_number') or pr.get('number'), 20)}",
        f"Source branch: {_clean(metadata.get('source') or pr.get('source'))}",
        f"Target branch: {_clean(metadata.get('target') or pr.get('target'))}",
        f"Affected microservices: {_clean(', '.join(services) if services else 'none', 300)}",
        f"Vulnerabilities: {count}",
        f"Categories: {_clean(', '.join(categories) if categories else 'none', 300)}",
        f"Severities: {_clean(', '.join(severities) if severities else 'none', 200)}",
        f"Pull request status: {_clean(status, 20)}",
        f"GitHub Actions workflow: {_clean(run_url, 500)}",
    ]
    return "\n".join(lines)[:3900]


def send_notification(
    report: dict[str, Any],
    bot_token: str,
    chat_id: str,
    *,
    metadata: dict[str, str] | None = None,
    connection_factory=http.client.HTTPSConnection,
) -> bool:
    """Send one plain-text message. Failures are warnings and never expose credentials."""
    message = build_message(report, metadata=metadata)
    if message is None:
        return False
    if not bot_token or not chat_id:
        print("::warning::Telegram notification skipped: required configuration is missing.", file=sys.stderr)
        return False

    endpoint = f"/bot{urllib.parse.quote(bot_token, safe='')}/sendMessage"
    body = urllib.parse.urlencode({"chat_id": chat_id, "text": message}).encode("utf-8")
    connection = None
    try:
        connection = connection_factory(TELEGRAM_HOST, timeout=15)
        connection.request(
            "POST",
            endpoint,
            body=body,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        response = connection.getresponse()
        if not 200 <= response.status < 300:
            print(f"::warning::Telegram notification failed (HTTP {response.status}).", file=sys.stderr)
            return False
        return True
    except Exception as error:  # Do not print exception text: URL may contain the bot token.
        print(f"::warning::Telegram notification failed ({type(error).__name__}).", file=sys.stderr)
        return False
    finally:
        if connection is not None:
            connection.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()

    try:
        report = json.loads(args.report.read_text(encoding="utf-8"))
        if not isinstance(report, dict):
            raise ValueError("report root must be an object")
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"::warning::Telegram notification skipped: report unavailable ({type(error).__name__}).", file=sys.stderr)
        return 0

    metadata = {
        key: value
        for key, value in {
            "repository": os.getenv("GITHUB_REPOSITORY"),
            "user": os.getenv("PR_AUTHOR"),
            "commit": os.getenv("HEAD_SHA"),
            "pr_number": os.getenv("PR_NUMBER"),
            "source": os.getenv("SOURCE_BRANCH"),
            "target": os.getenv("TARGET_BRANCH"),
            "run_url": os.getenv("WORKFLOW_URL"),
        }.items()
        if value
    }
    send_notification(
        report,
        os.getenv("TELEGRAM_BOT_TOKEN", ""),
        os.getenv("TELEGRAM_CHAT_ID", ""),
        metadata=metadata,
    )
    # Telegram is an independent, best-effort side channel.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
