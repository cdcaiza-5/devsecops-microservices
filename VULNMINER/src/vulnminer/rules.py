"""Reglas directas: patrones inequívocos que se reportan aunque el modelo los puntúe bajo.

Cada regla mira una línea, un bloque `catch`/`except` o una función que ignora un control
que recibe (`controls.py`), y trae su CWE, su categoría y su severidad. Las que también aparecen en código legítimo llevan severidad baja: avisan,
pero no bloquean el PR con la política por defecto.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

from .controls import unused_controls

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
    # None en las reglas de control ausente: las detecta la estructura, no un texto.
    pattern: re.Pattern[str] | None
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
    Rule(
        "default_credential",
        _rx(
            rf"\b(?:configure|set|put|setProperty|setdefault|define)\w*\(\s*"
            rf"(?:{_QUOTE}[^\"'`]*{_QUOTE}\s*,\s*)?{_QUOTE}(?:\w*[_.-])?passw(?:or)?d{_QUOTE}"
            rf"\s*,\s*{_QUOTE}[^\"'`\s$<{{]{{4,}}{_QUOTE}\s*\)"
        ),
        798,
        "Contraseña por defecto escrita en la configuración",
        "high",
        ("A07:2025",),
        ("API2:2023",),
    ),
    Rule(
        "signing_literal",
        _rx(
            r"\b(?:signing_?key|secret_?key|set_?signing_?key|sign_?with|hmacSha\w+)\w*\("
            rf"(?:[^,()]*,)?\s*{_QUOTE}[^\"'`\s$<{{]{{8,}}{_QUOTE}"
        ),
        321,
        "Clave de firma escrita en el código",
        "high",
        ("A04:2025",),
        ("API2:2023",),
    ),
    Rule(
        "path_concatenation",
        _rx(
            r"(?:\bopen|\bread\w*|\bsendFile|\bdownload|\bfile_get_contents|\bfopen|"
            r"\bFileInputStream|\bnew\s+File|\bPaths?\.(?:get|of)|\bunlink|\bcreateReadStream)"
            rf"\(\s*{_QUOTE}[^\"'`]*/{_QUOTE}{_CONCAT}"
        ),
        22,
        "Ruta de archivo construida concatenando una variable",
        "high",
        ("A01:2025",),
        unless=_rx(r"basename|secure_filename|getFileName\("),
    ),
    Rule(
        "debug_enabled",
        _rx(
            rf"{_QUOTE}debug{_QUOTE}(?:\s*\])?\s*(?:,|=>|=|:)\s*true\b|"
            r"app(?:lication)?(?:\([^()]*\))?\.run\(.{0,200}\bdebug\s*=\s*true\b"
        ),
        489,
        "Modo de depuración activado en la configuración",
        "medium",
        ("A02:2025",),
        ("API8:2023",),
    ),
    Rule(
        "tls_verification_disabled",
        _rx(r"\bverify\s*=\s*False\b", 0),
        295,
        "Verificación del certificado TLS desactivada",
        "high",
        ("A04:2025",),
        ("API10:2023",),
        unless=_rx(r"\bjwt\."),
    ),
    # Baja: no se ve si un middleware validó el cuerpo o si el modelo limita sus campos.
    Rule(
        "mass_assignment",
        _rx(
            r"\bObject\.assign\(\s*(?!\{)[\w$.]+\s*,\s*req(?:uest)?\.body\s*\)|"
            r"(?:->|::)(?:update|create|fill|forceFill)\(\s*\$req(?:uest)?->(?:all|input|post)\(\s*\)|"
            r"(?<![\w$.])(?-i:[A-Z]\w*)(?<!Service)\.(?:create|insertMany|updateOne|findByIdAndUpdate|"
            r"findOneAndUpdate)\((?:[^()]*,\s*)?req(?:uest)?\.body\s*[,)]|"
            r"\bnew\s+(?-i:[A-Z])\w*\(\s*req(?:uest)?\.body\s*\)"
        ),
        915,
        "Todos los campos de la petición se copian al modelo sin una lista permitida",
        "low",
        ("A01:2025",),
        ("API3:2023",),
    ),
    # Baja: `role === 'admin'` también es normal en una interfaz que solo oculta botones.
    Rule(
        "role_parameter",
        _rx(
            rf"(?<![\w$.>])\$?(?:role|user_?role)\s*={{2,3}}\s*"
            rf"{_QUOTE}(?:admin|root|superuser|manager|owner)|"
            rf"{_QUOTE}(?:admin|root|superuser)\w*{_QUOTE}\s*"
            r"(?:\.equals(?:IgnoreCase)?\(\s*role\s*\)|={2,3}\s*\$?role\b)"
        ),
        863,
        "El rol se compara desde una variable suelta y no desde el usuario autenticado",
        "low",
        ("A01:2025",),
        ("API5:2023",),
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

# Funciones que reciben un control y no lo usan; la clave es el tipo de `unused_controls`.
CONTROL_RULES = {
    "credential": Rule(
        "unused_credential",
        None,
        287,
        "La función recibe una credencial y nunca la comprueba",
        "high",
        ("A07:2025",),
        ("API2:2023",),
    ),
    "integrity": Rule(
        "unused_signature",
        None,
        345,
        "La función recibe una firma o resumen y nunca lo verifica",
        "medium",
        ("A08:2025",),
    ),
    "identity": Rule(
        "unused_identity",
        None,
        639,
        "Accede a un objeto por su id sin usar al usuario que recibe",
        "high",
        ("A01:2025",),
        ("API1:2023",),
    ),
    # Baja: puede bastar con que haya sesión, o el permiso comprobarse en otra capa.
    "identity_weak": Rule(
        "unused_identity_review",
        None,
        639,
        "Recibe al usuario y no lo usa; revise si falta comprobar su permiso",
        "low",
        ("A01:2025",),
        ("API1:2023",),
    ),
}

RULES = (*LINE_RULES, *BLOCK_RULES, *CONTROL_RULES.values())


def _chunks(line: str) -> list[str]:
    if len(line) <= CHUNK:
        return [line]
    return [line[start : start + CHUNK] for start in range(0, len(line) - CHUNK // 2, CHUNK // 2)]


def _line_rule(lines: list[str], index: int) -> Rule | None:
    line = lines[index]
    chunks = _chunks(line)
    for rule in LINE_RULES:
        for chunk in chunks:
            if not rule.pattern.search(chunk) or (rule.unless and rule.unless.search(chunk)):
                continue
            if rule.context:
                # En una línea minificada, «cerca» es el tramo y no las líneas vecinas.
                near = [chunk]
                if len(chunks) == 1:
                    near = lines[max(0, index - CONTEXT_LINES) : index + CONTEXT_LINES + 1]
                if not rule.context.search("\n".join(near)):
                    continue
            return rule
    return None


def rule_matches(code: str, suffix: str = "") -> list[tuple[int, Rule]]:
    """Devuelve (línea, regla), como máximo una por línea y en el orden de RULES.

    Las reglas de control ausente necesitan `suffix` (`.py`, `.ts`…) para leer funciones.
    """
    lines = code.splitlines()
    found: dict[int, Rule] = {}
    for index, line in enumerate(lines):
        if not COMMENT_RE.match(line) and (rule := _line_rule(lines, index)):
            found[index + 1] = rule
    for rule in BLOCK_RULES:
        number, counted = 1, 0
        for match in rule.pattern.finditer(code):
            number += code.count("\n", counted, match.start())
            counted = match.start()
            found.setdefault(number, rule)
    for line, kind in unused_controls(code, suffix.lower()):
        found.setdefault(line, CONTROL_RULES[kind])
    return sorted(found.items())
