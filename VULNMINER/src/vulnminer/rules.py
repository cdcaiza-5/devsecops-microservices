"""Reglas directas: patrones inequívocos que se reportan aunque el modelo los puntúe bajo.

Cada regla mira una línea (o un bloque `catch`/`except`) y trae su CWE, su categoría y
su severidad. Las que también aparecen en código legítimo llevan severidad baja: avisan,
pero no bloquean el PR con la política por defecto.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

COMMENT_RE = re.compile(r"^\s*(//|#(?!\[)|\*|/\*|--|<!--)")
CONTEXT_LINES = 3
# El autor del PR elige el código: las líneas largas se miran por tramos solapados y los
# patrones de bloque llevan cuantificadores acotados, para que ninguna entrada los cuelgue.
CHUNK = 1_000

_QUOTE = r"[\"'`]"
# Variable concatenada a continuación; las CONSTANTES_EN_MAYÚSCULAS no cuentan como entrada.
_CONCAT = r"\s*(?:\+|\.(?=\s*\$))\s*(?!(?-i:[A-Z][A-Z0-9_]+\b)(?!\s*\())[$\w(]"
_LOG_CALL = (
    r"(?:error_log|console\.(?:log|info|warn|error|debug)|\bprint(?:ln|f)?|"
    r"\blog(?:ger|ging)?\.(?:debug|info|warn|warning|error|critical))\s*\("
)


@dataclass(frozen=True)
class Rule:
    name: str
    pattern: re.Pattern[str]
    cwe: int
    description: str
    severity: str
    owasp: tuple[str, ...] = ()
    api: tuple[str, ...] = ()
    # Si está definido, debe aparecer en las líneas cercanas para que la regla aplique.
    context: re.Pattern[str] | None = None
    # Si aparece en la misma línea, el control ya está presente y la regla no aplica.
    unless: re.Pattern[str] | None = None


def _rx(pattern: str, flags: int = re.IGNORECASE) -> re.Pattern[str]:
    return re.compile(pattern, flags)


LINE_RULES = (
    Rule(
        "sql_concatenation",
        _rx(
            rf"{_QUOTE}\s*(?:select\b(?:(?!\bfrom\b).)*\bfrom|insert\s+into|"
            r"update\b(?:(?!\bset\b).)*\bset|delete\s+from)\b"
            rf".*{_QUOTE}{_CONCAT}"
        ),
        89,
        "Consulta SQL construida concatenando una variable",
        "high",
        ("A05:2025",),
    ),
    Rule(
        "sql_interpolation",
        _rx(
            r"\b(?:query|execute|executemany|raw)\s*\(\s*"
            r"(?:f[\"'].*\b(?:select|insert|update|delete)\b.*\{|"
            r"`.*\b(?:select|insert|update|delete)\b.*\$\{|"
            r"String\.format\(\s*\".*\b(?:select|insert|update|delete)\b.*%s)"
        ),
        89,
        "Consulta SQL construida interpolando una variable",
        "high",
        ("A05:2025",),
    ),
    Rule(
        "predictable_random",
        _rx(
            r"(?:\bMath\.random\(|\bnew\s+(?:java\.util\.)?Random\(|"
            r"\brandom\.(?:randint|random|randrange|choice|choices)\(|\b(?:mt_)?rand\()",
            0,
        ),
        338,
        "Generador aleatorio predecible en un valor de seguridad",
        "high",
        ("A04:2025",),
        context=_rx(
            r"token|otp|passw|secret|session|reset|invit|nonce|\bsalt|api_?key|csrf|"
            r"verif|recover|credential"
        ),
    ),
    Rule(
        "weak_password_hash",
        _rx(r"\b(?:md5|sha-?1)\b"),
        328,
        "Contraseña protegida con un hash débil (MD5 o SHA-1)",
        "high",
        ("A04:2025",),
        context=_rx(r"passw|contrase"),
    ),
    Rule(
        "secret_logged",
        _rx(rf"{_LOG_CALL}\s*(?:{_QUOTE}[^\"'`]*{_QUOTE}\s*,)?[^\"'`]*\b\$?\w*(?:password|secret|token|credential)\w*\s*[,)]"),
        532,
        "Secreto o credencial escrito en el registro",
        "medium",
        ("A09:2025",),
        unless=_rx(r"mask|redact|hash|len\(|\.length"),
    ),
    Rule(
        "html_concatenation",
        _rx(rf"{_QUOTE}\s*<[a-z][^\"`]*{_QUOTE}{_CONCAT}"),
        79,
        "HTML construido concatenando una variable sin escapar",
        "medium",
        ("A05:2025",),
        unless=_rx(r"escape|sanitiz|encode|purify|htmlspecialchars"),
    ),
    Rule(
        "cors_wildcard",
        _rx(rf"access-control-allow-origin{_QUOTE}?\s*[,:=]\s*{_QUOTE}\*{_QUOTE}"),
        942,
        "CORS abierto a cualquier origen",
        "medium",
        ("A02:2025",),
        ("API8:2023",),
    ),
    Rule(
        "hardcoded_password_check",
        _rx(
            rf"(?:\bpassw(?:or)?d\s*={{2,3}}\s*{_QUOTE}[^\"'`]{{4,}}{_QUOTE}|"
            rf"{_QUOTE}[^\"'`]{{4,}}{_QUOTE}\.equals\(\s*passw(?:or)?d\s*\)|"
            rf"\bpassw(?:or)?d\.equals\(\s*{_QUOTE}[^\"'`]{{4,}}{_QUOTE})"
        ),
        798,
        "Contraseña comparada con un valor escrito en el código",
        "high",
        ("A07:2025",),
        ("API2:2023",),
    ),
)

BLOCK_RULES = (
    Rule(
        "fail_open",
        _rx(
            r"(?:\bexcept\b[^\n]{0,200}:[^\S\n]{0,20}\n\s{0,200}return\s{1,20}True\b|"
            r"\bcatch\s{0,20}(?:\([^()]{0,200}\))?\s{0,20}\{\s{0,200}return\s{1,20}true\b)"
        ),
        636,
        "Un error se trata como éxito",
        "low",
        ("A10:2025",),
    ),
    Rule(
        "error_detail_returned",
        _rx(
            r"(?:\bexcept\b[^\n]{0,200}\bas\s{1,20}(?P<py>\w{1,60})\s{0,20}:[^\S\n]{0,20}\n"
            r"\s{0,200}return\s{1,20}(?:str|repr)\((?P=py)\)|"
            r"\bcatch\s{0,20}\([^()]{0,200}?\$?\b(?P<js>\w{1,60})(?:\s{0,20}:\s{0,20}\w{1,60})?"
            r"\s{0,20}\)\s{0,20}\{\s{0,200}return\s{1,20}[^;\n]{0,300}"
            r"(?:\$?(?P=js)(?:\.|->)(?:message|stack|getMessage|toString)|String\(\$?(?P=js)\)))"
        ),
        209,
        "El detalle interno del error se devuelve al cliente",
        "low",
        ("A10:2025",),
    ),
)

RULES = (*LINE_RULES, *BLOCK_RULES)


def _chunks(line: str) -> list[str]:
    if len(line) <= CHUNK:
        return [line]
    return [line[start : start + CHUNK] for start in range(0, len(line) - CHUNK // 2, CHUNK // 2)]


def rule_matches(code: str) -> list[tuple[int, Rule]]:
    """Devuelve (línea, regla), como máximo una por línea y en el orden de RULES."""
    lines = code.splitlines()
    found: dict[int, Rule] = {}
    for index, line in enumerate(lines):
        if COMMENT_RE.match(line):
            continue
        chunks = _chunks(line)
        for rule in LINE_RULES:
            if not any(map(rule.pattern.search, chunks)) or (
                rule.unless and rule.unless.search(line)
            ):
                continue
            if rule.context:
                start = max(0, index - CONTEXT_LINES)
                near = "\n".join(lines[start : index + CONTEXT_LINES + 1])
                if not rule.context.search(near):
                    continue
            found[index + 1] = rule
            break
    for rule in BLOCK_RULES:
        for match in rule.pattern.finditer(code):
            found.setdefault(code.count("\n", 0, match.start()) + 1, rule)
    return sorted(found.items())
