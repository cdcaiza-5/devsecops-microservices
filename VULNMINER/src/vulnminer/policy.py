"""Política de bloqueo del PR y forma final del reporte (tabla 1 y contrato 3)."""
from __future__ import annotations

from datetime import datetime, timezone

from . import __version__

EXIT_OK = 0
EXIT_BLOCKED = 1
EXIT_ERROR = 2

SEVERITY_LEVELS = ("low", "medium", "high")
FAIL_ON_CHOICES = (*SEVERITY_LEVELS, "none")
DEFAULT_FAIL_ON = "medium"

REPORT_HEAD = (
    "tool",
    "version",
    "generated_at",
    "repository",
    "commit",
    "run_url",
    "project_root",
    "project_name",
    "pr",
    "standards",
    "summary",
    "result",
)


def policy_label(fail_on: str) -> str:
    return "none" if fail_on == "none" else f"severity >= {fail_on}"


def is_blocking(severity: str | None, fail_on: str) -> bool:
    if fail_on == "none":
        return False
    if severity not in SEVERITY_LEVELS:
        return True  # severidad desconocida: se bloquea por precaución
    return SEVERITY_LEVELS.index(severity) >= SEVERITY_LEVELS.index(fail_on)


def _ordered(report: dict) -> dict:
    ordered = {key: report[key] for key in REPORT_HEAD if key in report}
    ordered.update((key, value) for key, value in report.items() if key not in ordered)
    return ordered


def apply_policy(report: dict, fail_on: str, metadata: dict | None = None) -> dict:
    """Marca los hallazgos bloqueantes y agrega `result` y los datos de la ejecución."""
    blocking = 0
    for finding in report["findings"]:
        finding["blocking"] = is_blocking(finding.get("severity_estimate"), fail_on)
        blocking += finding["blocking"]
    result = {
        "status": "blocked" if blocking else "approved",
        "exit_code": EXIT_BLOCKED if blocking else EXIT_OK,
        "blocking_findings": blocking,
        "policy": policy_label(fail_on),
        "error": None,
    }
    return _ordered({**report, **(metadata or {}), "result": result})


def error_report(
    message: str,
    fail_on: str,
    standards: set[str],
    pr: dict | None = None,
    metadata: dict | None = None,
) -> dict:
    """Reporte de un análisis que no se completó: sin hallazgos y con el motivo."""
    return _ordered(
        {
            "tool": "VULNMINER",
            "version": __version__,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            **(metadata or {}),
            "pr": pr or {},
            "standards": sorted(standards),
            "summary": {
                "microservices": 0,
                "files_analyzed": 0,
                "potential_findings": 0,
                "categories_demonstrated": {"owasp_top10_2025": {}, "owasp_api_2023": {}},
            },
            "result": {
                "status": "error",
                "exit_code": EXIT_ERROR,
                "blocking_findings": 0,
                "policy": policy_label(fail_on),
                "error": message,
            },
            "findings": [],
        }
    )
