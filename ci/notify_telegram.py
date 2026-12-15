#!/usr/bin/env python3
"""Send detailed, best-effort VULNMINER reports to Telegram."""

from __future__ import annotations

import argparse
import http.client
import json
import math
import os
import re
import sys
import urllib.parse
from collections import Counter, defaultdict
from pathlib import Path
from pathlib import PureWindowsPath
from typing import Any


NOTIFIABLE_STATUSES = {"blocked", "error"}
TELEGRAM_HOST = "api.telegram.org"
TELEGRAM_TEXT_BUDGET = 3900  # Telegram allows 4096; retain headroom for UTF-16 accounting.
FIELD_CHUNK_UNITS = 1500
SEVERITY_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}
FINDING_STATUSES = {"requires_manual_review", "unclassified_review_required"}
_BIDI_CONTROLS = {
    "\u061c", "\u200e", "\u200f", "\u202a", "\u202b", "\u202c",
    "\u202d", "\u202e", "\u2066", "\u2067", "\u2068", "\u2069",
}

_SECRET_ASSIGNMENT = re.compile(
    r"(?i)\b(password|passphrase|secret|api[_-]?key|access[_-]?key|"
    r"token|authorization|credential|chat[_-]?id)\b\s*[:=]\s*"
    r"(?:\"[^\"]*\"|'[^']*'|[^\s,;]+)"
)
_BEARER = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]+")
_TELEGRAM_TOKEN = re.compile(r"\b\d{6,}:[A-Za-z0-9_-]{20,}\b")
_GITHUB_TOKEN = re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")
_AWS_KEY = re.compile(r"\bAKIA[0-9A-Z]{16}\b")
_PRIVATE_KEY = re.compile(
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----.*?"
    r"-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    re.DOTALL,
)
_EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_RUN_ID = re.compile(r"/actions/runs/(\d+)(?:\b|$)")


def _utf16_units(value: str) -> int:
    """Telegram counts astral Unicode characters as two UTF-16 code units."""
    return len(value.encode("utf-16-le")) // 2


def _redact(value: str) -> str:
    """Remove common credential and personal-contact forms from report text."""
    value = _PRIVATE_KEY.sub("[clave privada omitida]", value)
    value = _SECRET_ASSIGNMENT.sub(lambda match: f"{match.group(1)}=[REDACTADO]", value)
    value = _BEARER.sub("Bearer [REDACTADO]", value)
    value = _TELEGRAM_TOKEN.sub("[token omitido]", value)
    value = _GITHUB_TOKEN.sub("[token omitido]", value)
    value = _AWS_KEY.sub("[clave omitida]", value)
    value = _EMAIL.sub("[correo omitido]", value)
    return value


def _safe_text(value: Any) -> str | None:
    """Accept only scalar report fields; flatten layout control and redact secrets."""
    if value is None or isinstance(value, (dict, list, tuple, set)) or isinstance(value, bool):
        return None
    if not isinstance(value, (str, int, float)):
        return None
    if isinstance(value, float) and not math.isfinite(value):
        return None
    text = "".join(f" [U+{ord(char):04X}] " if char in _BIDI_CONTROLS else char for char in str(value))
    text = " ".join(text.split())
    text = _redact(text).strip()
    return text or None


def _safe_severity(value: Any) -> str | None:
    """Return only severity levels emitted by VULNMINER's policy/catalog."""
    text = _safe_text(value)
    normalized = text.lower() if text else None
    return normalized if normalized in SEVERITY_ORDER else None


def _safe_finding_status(value: Any) -> str | None:
    """Allow only the scanner's documented finding status values."""
    text = _safe_text(value)
    return text if text in FINDING_STATUSES else None


def _safe_file_path(value: Any) -> str | None:
    """Keep relative VULNMINER paths while rejecting absolute/traversal locations."""
    if not isinstance(value, str) or any(char in _BIDI_CONTROLS or ord(char) < 32 for char in value):
        return None
    path = value.replace("\\", "/")
    if not path or path.startswith("/") or PureWindowsPath(value).drive:
        return None
    if any(part == ".." for part in path.split("/")):
        return None
    return _safe_text(path)


def _safe_line(value: Any) -> int | None:
    """Accept only positive integer source line numbers."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value if value > 0 else None
    if isinstance(value, str) and value.isascii() and value.isdigit():
        line = int(value)
        return line if line > 0 else None
    return None


def _split_text(value: str, limit: int) -> list[str]:
    """Split without truncation, preferring word boundaries and honoring UTF-16 limits."""
    if limit < 1:
        raise ValueError("split limit must be positive")
    remaining = value
    chunks: list[str] = []
    while _utf16_units(remaining) > limit:
        units = 0
        cut = 0
        for index, char in enumerate(remaining):
            width = 2 if ord(char) > 0xFFFF else 1
            if units + width > limit:
                break
            units += width
            cut = index + 1
        if cut == 0:
            cut = 1
        boundary = remaining.rfind(" ", 0, cut + 1)
        if boundary > 0:
            cut = boundary
        chunks.append(remaining[:cut].rstrip())
        remaining = remaining[cut:].lstrip()
    if remaining or not chunks:
        chunks.append(remaining)
    return chunks


def _field_lines(label: str, value: Any, *, chunk_units: int = FIELD_CHUNK_UNITS) -> list[str]:
    text = _safe_text(value)
    if text is None:
        return []
    prefix = f"{label}: "
    chunks = _split_text(text, chunk_units)
    return [prefix + chunks[0], *[f"{label} (continuación): {chunk}" for chunk in chunks[1:]]]


def _format_confidence(value: Any) -> str | None:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        numeric = float(value)
        if math.isfinite(numeric) and 0 <= numeric <= 1:
            return f"{numeric:.2%}"
    return _safe_text(value)


def _dict(value: Any) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def _list(value: Any) -> list[Any]:
    return value if isinstance(value, list) else []


def _categories(finding: dict[str, Any]) -> list[str]:
    output: list[str] = []
    for key, standard in (
        ("owasp_top10_2025", "OWASP Top 10:2025"),
        ("owasp_api_2023", "OWASP API Security:2023"),
    ):
        for category in _list(finding.get(key)):
            if not isinstance(category, dict):
                continue
            code = _safe_text(category.get("code"))
            name = _safe_text(category.get("name"))
            if not code and not name:
                continue
            label = " ".join(part for part in (code, name) if part)
            confidence = _format_confidence(category.get("confidence"))
            if confidence:
                label += f" ({confidence})"
            output.append(f"{standard}: {label}")
    return output


def _coverage_lines(report: dict[str, Any]) -> list[str]:
    coverage = _dict(report.get("category_coverage"))
    labels = (
        ("owasp_top10_2025", "OWASP Top 10:2025"),
        ("owasp_api_2023", "OWASP API Security:2023"),
    )
    lines: list[str] = []
    for key, label in labels:
        value = _dict(coverage.get(key))
        evaluated = [text for item in _list(value.get("evaluated")) if (text := _safe_text(item))]
        not_evaluated = [text for item in _list(value.get("not_evaluated")) if (text := _safe_text(item))]
        if evaluated or not_evaluated:
            lines.extend(
                _field_lines(
                    f"Cobertura {label}",
                    f"Evaluadas: {', '.join(evaluated) or 'ninguna'}; "
                    f"no evaluadas: {', '.join(not_evaluated) or 'ninguna'}",
                )
            )
    return lines


def _category_summary(findings: list[dict[str, Any]]) -> list[str]:
    counts: dict[tuple[str, str, str], int] = Counter()
    for finding in findings:
        for key, label in (
            ("owasp_top10_2025", "OWASP 2025"),
            ("owasp_api_2023", "OWASP API 2023"),
        ):
            for item in _list(finding.get(key)):
                if not isinstance(item, dict):
                    continue
                code = _safe_text(item.get("code"))
                name = _safe_text(item.get("name"))
                if code or name:
                    counts[(label, code or "", name or "")] += 1
    lines: list[str] = []
    for (standard, code, name), count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])):
        label = " ".join(part for part in (standard, code, name) if part)
        lines.extend(_field_lines("Categoría", f"{label} — {count} hallazgo(s)"))
    return lines or ["Categorías: sin categoría asignada en los hallazgos."]


def _service_index(report: dict[str, Any]) -> dict[str, dict[str, Any]]:
    services: dict[str, dict[str, Any]] = {}
    for service in _list(report.get("services")):
        if isinstance(service, dict):
            name = _safe_text(service.get("name"))
            if name:
                services[name] = service
    return services


def _finding_sort_key(finding: dict[str, Any]) -> tuple[int, str, int]:
    severity = _safe_severity(finding.get("severity_estimate")) or ""
    service = _safe_text(finding.get("microservice")) or "(servicio no indicado)"
    line_number = _safe_line(finding.get("line")) or 0
    return SEVERITY_ORDER.get(severity, len(SEVERITY_ORDER)), service.casefold(), line_number


def _finding_block(index: int, finding: dict[str, Any]) -> tuple[list[str], list[str]]:
    finding_id = _safe_text(finding.get("id")) or str(index)
    severity = _safe_severity(finding.get("severity_estimate"))
    blocking = finding.get("blocking")
    decision = "bloqueante" if blocking is True else "no bloqueante" if blocking is False else None
    title_suffix = " · ".join(part for part in (severity.upper() if severity else None, decision) if part)
    title = f"🔎 Hallazgo {finding_id}" + (f" · {title_suffix}" if title_suffix else "")
    lines = [title]

    fields = (
        ("Servicio", finding.get("microservice")),
        ("Archivo", _safe_file_path(finding.get("file"))),
        ("Lenguaje", finding.get("language")),
        ("Línea", _safe_line(finding.get("line"))),
        ("Problema detectado", finding.get("problem")),
        ("CWE", finding.get("cwe")),
    )
    for label, value in fields:
        lines.extend(_field_lines(label, value))

    category_lines = _categories(finding)
    if category_lines:
        lines.extend(_field_lines("Clasificación", "; ".join(category_lines)))
    lines.extend(_field_lines("Confianza del modelo", _format_confidence(finding.get("confidence"))))
    lines.extend(_field_lines("Confianza de categoría", _format_confidence(finding.get("category_confidence"))))
    lines.extend(_field_lines("Severidad estimada", severity))
    lines.extend(_field_lines("Base de severidad", finding.get("severity_basis")))
    lines.extend(_field_lines("Estado del hallazgo", _safe_finding_status(finding.get("status"))))
    lines.extend(_field_lines("Base de clasificación", finding.get("classification_basis")))

    evidence = _dict(finding.get("evidence"))
    # Explicit allowlist: the report's line_excerpt is never read or serialized.
    lines.extend(_field_lines("Evidencia contextual", evidence.get("description")))

    recommendations = [
        text for item in _list(finding.get("recommendations")) if (text := _safe_text(item))
    ]
    for recommendation in recommendations:
        lines.extend(_field_lines("Mitigación recomendada", recommendation))
    return lines, recommendations


def _build_header(
    status: str, report: dict[str, Any], metadata: dict[str, Any]
) -> list[str]:
    title = "🚨 ALERTA DE SEGURIDAD — " + status.upper()
    lines = [title]
    run_url = metadata.get("run_url") or report.get("run_url")
    run_id = metadata.get("run_id")
    if not run_id and isinstance(run_url, str):
        match = _RUN_ID.search(run_url)
        run_id = match.group(1) if match else None
    lines.extend(_field_lines("Ejecución", run_id or "no disponible"))

    pr = _dict(report.get("pr"))
    values = (
        ("Repositorio", metadata.get("repository") or report.get("repository")),
        ("Usuario GitHub", metadata.get("user") or pr.get("author")),
        ("Commit", metadata.get("commit") or report.get("commit")),
        ("Pull Request", metadata.get("pr_number") or pr.get("number")),
        ("Título", pr.get("title")),
        ("Rama origen", metadata.get("source") or pr.get("source")),
        ("Rama destino", metadata.get("target") or pr.get("target")),
    )
    for label, value in values:
        lines.extend(_field_lines(label, value))
    pr_url = metadata.get("pr_url")
    if pr_url:
        lines.extend(_field_lines("Pull Request", pr_url))
    if run_url:
        lines.extend(_field_lines("GitHub Actions", run_url))
    return lines


def _pack_blocks(blocks: list[list[str]], max_units: int) -> list[str]:
    """Pack blocks into pages; split oversized blocks with an explicit continuation title."""
    normalized: list[list[str]] = []
    for block in blocks:
        if not block:
            continue
        title, *rest = block
        chunks: list[list[str]] = []
        current = [title]
        current_size = _utf16_units(title)
        for line in rest:
            size = _utf16_units(line) + 1
            if current_size + size > max_units and len(current) > 1:
                chunks.append(current)
                current = [f"{title} (continuación)"]
                current_size = _utf16_units(current[0])
            if current_size + size > max_units:
                # Field lines are already split; this is a defensive fallback.
                available = max(1, max_units - current_size - 1)
                pieces = _split_text(line, available)
                for piece_index, piece in enumerate(pieces):
                    continuation = piece if piece_index == 0 else f"↳ {piece}"
                    if current_size + _utf16_units(continuation) + 1 > max_units:
                        chunks.append(current)
                        current = [f"{title} (continuación)"]
                        current_size = _utf16_units(current[0])
                    current.append(continuation)
                    current_size += _utf16_units(continuation) + 1
            else:
                current.append(line)
                current_size += size
        if current:
            chunks.append(current)
        normalized.extend(chunks)

    pages: list[list[str]] = []
    current_lines: list[str] = []
    current_size = 0
    for block in normalized:
        rendered = "\n".join(block)
        size = _utf16_units(rendered) + (2 if current_lines else 0)
        if current_lines and current_size + size > max_units:
            pages.append("\n\n".join(current_lines))
            current_lines = []
            current_size = 0
            size = _utf16_units(rendered)
        current_lines.append(rendered)
        current_size += size
    if current_lines:
        pages.append("\n\n".join(current_lines))
    return pages


def build_message(
    report: dict[str, Any], *, metadata: dict[str, Any] | None = None
) -> list[str] | None:
    """Build allowlisted report messages for blocked/error results only."""
    result = _dict(report.get("result"))
    status = result.get("status")
    if not isinstance(status, str) or status not in NOTIFIABLE_STATUSES:
        return None
    metadata = metadata or {}
    header_lines = _build_header(status, report, metadata)
    header = "\n".join(header_lines)
    findings = [item for item in _list(report.get("findings")) if isinstance(item, dict)]
    blocks: list[list[str]] = []

    tool = _safe_text(report.get("tool"))
    version = _safe_text(report.get("version"))
    generated_at = _safe_text(report.get("generated_at"))
    intro = ["📋 RESUMEN EJECUTIVO"]
    if tool or version:
        intro.extend(_field_lines("Analizador", " ".join(x for x in (tool, version) if x)))
    intro.extend(_field_lines("Generado", generated_at))
    standards = [text for item in _list(report.get("standards")) if (text := _safe_text(item))]
    if standards:
        intro.extend(_field_lines("Estándares", ", ".join(standards)))

    summary = _dict(report.get("summary"))
    if status == "blocked":
        affected_services = {
            _safe_text(item.get("microservice"))
            for item in findings
            if _safe_text(item.get("microservice"))
        }
        intro.extend(_field_lines("Hallazgos potenciales", summary.get("potential_findings", len(findings))))
        intro.extend(_field_lines("Hallazgos bloqueantes", result.get("blocking_findings")))
        intro.extend(_field_lines("Microservicios analizados", summary.get("microservices")))
        intro.extend(_field_lines("Archivos analizados", summary.get("files_analyzed")))
        intro.extend(_field_lines("Microservicios afectados", ", ".join(sorted(affected_services)) or "ninguno"))

        severity_counts = Counter(
            _safe_severity(item.get("severity_estimate")) or "no informada"
            for item in findings
        )
        severity_lines = [f"{name}: {count}" for name, count in sorted(
            severity_counts.items(), key=lambda pair: (SEVERITY_ORDER.get(pair[0], 99), pair[0])
        )]
        intro.extend(_field_lines("Distribución por severidad", "; ".join(severity_lines) or "sin hallazgos"))
        intro.extend(_category_summary(findings))
        intro.extend(_coverage_lines(report))
    else:
        intro.append("VULNMINER no completó el análisis; el número y la clasificación de hallazgos no están disponibles.")
    blocks.append(intro)

    if status == "blocked":
        blocked_count = result.get("blocking_findings")
        blocked_text = (
            f"VULNMINER identificó hallazgos que incumplen la política "
            f"{_safe_text(result.get('policy')) or 'de bloqueo'}"
        )
        if isinstance(blocked_count, int) and not isinstance(blocked_count, bool):
            blocked_text += f" ({blocked_count} bloqueante(s))."
        else:
            blocked_text += "."
        decision = ["⛔ DECISIÓN DEL PIPELINE"]
        decision.extend(_field_lines("Resultado", blocked_text))
        decision.extend([
            "El Pull Request permanece bloqueado. Corrige los hallazgos y publica un nuevo commit para ejecutar otro análisis."
        ])
        blocks.append(decision)

        services = _service_index(report)
        grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for finding in findings:
            grouped[_safe_text(finding.get("microservice")) or "Servicio no indicado"].append(finding)
        service_order = sorted(
            grouped,
            key=lambda name: (
                min((_finding_sort_key(item)[0] for item in grouped[name]), default=99),
                name.casefold(),
            ),
        )
        index = 0
        all_recommendations: list[str] = []
        for service_name in service_order:
            service = services.get(service_name, {})
            service_lines = [f"🧩 MICROSERVICIO: {service_name}"]
            service_fields = (
                ("Ruta del servicio", service.get("path")),
                ("Archivos del servicio analizados", service.get("files")),
                ("Tecnologías", ", ".join(
                    text for item in _list(service.get("technologies")) if (text := _safe_text(item))
                )),
            )
            for label, value in service_fields:
                service_lines.extend(_field_lines(label, value))
            blocks.append(service_lines)
            for finding in sorted(grouped[service_name], key=_finding_sort_key):
                index += 1
                card, recommendations = _finding_block(index, finding)
                blocks.append(card)
                all_recommendations.extend(recommendations)

        if all_recommendations:
            actions = ["🛠️ RESUMEN DE ACCIONES RECOMENDADAS"]
            for recommendation in dict.fromkeys(all_recommendations):
                actions.extend(_field_lines("Revisar", recommendation))
            blocks.append(actions)
    else:
        error_lines = ["⚠️ DIAGNÓSTICO DEL ANÁLISIS"]
        error_lines.append(
            "VULNMINER no pudo completar el análisis. Este estado no significa que no existan vulnerabilidades ni que se hayan confirmado hallazgos."
        )
        error_lines.extend(_field_lines("Detalle técnico informado", result.get("error")))
        error_lines.extend(_field_lines("Código de salida", result.get("exit_code")))
        error_lines.extend(_field_lines("Política configurada", result.get("policy")))
        if not findings:
            error_lines.append("Microservicio afectado: no determinable con el reporte de error.")
        error_lines.append(
            "La integración queda detenida porque el análisis no terminó. Consulta el log completo de GitHub Actions, corrige la causa y repite el análisis."
        )
        blocks.append(error_lines)

    header_units = _utf16_units(header)
    page_label_reserve = 24
    body_budget = TELEGRAM_TEXT_BUDGET - header_units - page_label_reserve - 4
    if body_budget <= 100:
        # Event metadata is expected to be short; keep a fixed safety margin if malformed.
        body_budget = 100
    pages = _pack_blocks(blocks, body_budget)
    total = len(pages)
    messages: list[str] = []
    for index, page in enumerate(pages, 1):
        message = f"{header}\n\n{page}\n\nParte {index}/{total}"
        if _utf16_units(message) > TELEGRAM_TEXT_BUDGET:
            # Defensive split if a future header field exceeds the expected size.
            raise ValueError("Telegram message pagination exceeded the configured text budget")
        messages.append(message)
    return messages


def send_notification(
    report: dict[str, Any],
    bot_token: str,
    chat_id: str,
    *,
    metadata: dict[str, Any] | None = None,
    connection_factory=http.client.HTTPSConnection,
) -> bool:
    """Send every page. Any delivery problem is a warning and never fatal to CI."""
    messages = build_message(report, metadata=metadata)
    if messages is None:
        return False
    if not bot_token or not chat_id:
        print("::warning::Telegram notification skipped: required configuration is missing.", file=sys.stderr)
        return False

    endpoint = f"/bot{urllib.parse.quote(bot_token, safe='')}/sendMessage"
    for message in messages:
        connection = None
        try:
            connection = connection_factory(TELEGRAM_HOST, timeout=15)
            body = urllib.parse.urlencode({"chat_id": chat_id, "text": message}).encode("utf-8")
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
            try:
                payload = json.loads(response.read().decode("utf-8"))
            except (AttributeError, UnicodeDecodeError, json.JSONDecodeError):
                print("::warning::Telegram notification failed (invalid API response).", file=sys.stderr)
                return False
            if not isinstance(payload, dict) or payload.get("ok") is not True:
                print("::warning::Telegram notification failed (API rejected the message).", file=sys.stderr)
                return False
        except Exception as error:  # Do not log exception text; it may contain the token URL.
            print(f"::warning::Telegram notification failed ({type(error).__name__}).", file=sys.stderr)
            return False
        finally:
            if connection is not None:
                try:
                    connection.close()
                except Exception as error:  # Closing a socket cannot change pipeline outcome.
                    print(f"::warning::Telegram connection cleanup failed ({type(error).__name__}).", file=sys.stderr)
    return True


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
            "pr_url": os.getenv("PR_URL"),
            "source": os.getenv("SOURCE_BRANCH"),
            "target": os.getenv("TARGET_BRANCH"),
            "run_id": os.getenv("WORKFLOW_RUN_ID"),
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
