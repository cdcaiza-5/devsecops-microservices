"""Features léxicas y señales estáticas consumidas por los clasificadores ML."""
from __future__ import annotations

import re

from sklearn.feature_extraction import DictVectorizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.preprocessing import FunctionTransformer

SIGNALS = {
    "sql_sink": r"(?i)(execute|query(?!Selector)|rawQuery|createQuery)\s*\(?.{0,100}(select|insert|update|delete)",
    "sql_parameterized": r"(?i)(prepareStatement|execute\([^)]*\?|execute\([^)]*,\s*\(|text\([^)]*:[a-z_])",
    "html_sink": r"(?i)(innerHTML|outerHTML|document\.write|\.html\s*\(|res\.send\s*\().{0,100}(req|request|input|param|user)",
    "safe_text_sink": r"(?i)(textContent|innerText|escape\(|sanitize\()",
    "shell_sink": r"(?i)(os\.system|subprocess\.(run|Popen|call)|Runtime\.getRuntime|exec\s*\().{0,120}(input|request|param|host)",
    "shell_safe": r"(?i)(shell\s*=\s*False|ProcessBuilder|subprocess\.(run|Popen)\(\s*\[)",
    "path_sink": r"(?i)(sendFile|readFile|FileInputStream|open\s*\().{0,100}(path|file|param|request)",
    "path_guard": r"(?i)(normalize\(\)|realpath|resolve\(\)|startsWith\(|is_relative_to)",
    "weak_crypto": r"(?i)\b(md5|sha-?1|des|rc4|ecb)\b",
    "safe_crypto": r"(?i)\b(argon2|bcrypt|scrypt|sha-?256|sha-?512|aes/gcm)\b",
    "unsafe_deserialization": r"(?i)(pickle\.loads|ObjectInputStream|yaml\.load\s*\(|readObject\s*\()",
    "debug_enabled": r"(?i)(debug\s*=\s*true|DEBUG\s*:\s*true|exposure\.include\s*=\s*\*|include\s*:\s*['\"]\*['\"]|management\.endpoints|include-stacktrace|allow_credentials\s*:\s*true|allowallorigins|origin\s*:\s*['\"]\*['\"]|privileged\s*:\s*true|user\s+root\b)",
    "external_request": r"(?i)((?<![.\w])(requests\.(get|post|request)|((window|globalThis|self)\.)?fetch\s*\()|openConnection\s*\(|axios\.(get|post)|urllib\.request)",
    "insecure_tls": r"(?i)(verify\s*=\s*false|rejectunauthorized\s*:\s*false|insecure_skip_verify|trustallcerts)",
    "hardcoded_secret": r"(?i)(password|secret|api_?key|jwt_?secret|token)\s*[:=]\s*['\"][^'\"]{6,}['\"]",
    "owner_check": r"(?i)(owner_?id|findByOwner|current_user\.id|request\.user\.id|req\.user\.id|@CurrentUser|principal\.getName|authorize|isAuthorized)",
    "auth_check": r"(?i)(authenticate|verifyToken|jwt\.verify|hasRole|isAuthenticated|@PreAuthorize|@UseGuards|AuthGuard|CanActivate|permission_classes|login_required|\[Authorize\])",
    "resource_limit": r"(?i)(rate.?limit|max.?content.?length|timeout\s*=|maxRequestSize|throttle)",
    "mass_assignment": r"(?i)(Object\.assign\s*\([^,]+,\s*(req|request)\.|\.update\s*\(\s*(req|request)\.(body|json))",
    "exception_suppressed": r"(?i)(except\s*:\s*pass|catch\s*\([^)]*\)\s*\{\s*\}|catch\s*\([^)]*\)\s*\{\s*return\s+null)",
    "dependency_source": r"(?i)(https?://[^\s'\"]+\.(jar|whl|tgz)|\*\s*\n|latest['\"]|dependency-check|checksum)",
    "security_logging": r"(?i)(audit|security.?event|logger\.(warn|error|info)|logging\.(warning|error|critical))",
}

_COMPILED_SIGNALS = [
    (name, re.compile(pattern.replace("(?i)", "").lower(), re.ASCII))
    for name, pattern in SIGNALS.items()
]
_HTTP_ENDPOINT_RE = re.compile(
    r"(@app\.(get|post|put|delete|patch|route)|@(get|post|put|delete|patch)mapping|"
    r"@requestmapping|@controller|@restcontroller|@(get|post|put|delete|patch)\s*\(|"
    r"router\.(get|post|put|delete|patch)|@router\.(get|post|put|delete|patch)|"
    r"@blueprint\.route|app\.(get|post|put|delete|patch)|pages/api/|app/api/|"
    r"export\s+(async\s+)?function\s+(get|post|put|delete))",
    re.ASCII,
)


_BLOCK_COMMENTS = {"/*": "*/", "<!--": "-->"}
_TOKEN_RE = re.compile(
    r"""(?mx)
    (?P<text>
        \"\"\"[\s\S]*?\"\"\" | \'\'\'[\s\S]*?\'\'\'
      | "[^"\\\n]*(?:\\[\s\S][^"\\\n]*)*" | '[^'\\\n]*(?:\\[\s\S][^'\\\n]*)*'
      | `[^`\\]*(?:\\[\s\S][^`\\]*)*`
      | \\[\s\S]
    )
    | (?P<block> /\* | <!-- )
    | (?<![:\w/])//[^\n]*
    | ^[ \t]*\#(?=[\s!\#])[^\n]* | (?<=\s)\#(?=\s)[^\n]*
    | ^[ \t]*\*+/ | ^[ \t]*\*(?=\s)[^\n]*
    """
)
_LINE_END_RE = re.compile(r"(?m)$")


def strip_comments(code: str) -> str:
    """Quita los comentarios sin saber el lenguaje; conserva cadenas y saltos de línea.

    Un comentario sin cierre se quita solo hasta el fin de su línea: un `/*` suelto no puede
    ocultarle al modelo el resto del archivo.
    """
    last_close = {close: code.rfind(close) for close in _BLOCK_COMMENTS.values()}
    kept: list[str] = []
    position = 0
    while token := _TOKEN_RE.search(code, position):
        kept.append(code[position : token.start()])
        position = token.end()
        if token["text"]:
            kept.append(token["text"])
        elif token["block"]:
            close = _BLOCK_COMMENTS[token["block"]]
            if last_close[close] >= position:
                end = code.index(close, position) + len(close)
            else:
                end = _LINE_END_RE.search(code, position).start()
            kept.append("\n" * code.count("\n", position, end))
            position = end
    kept.append(code[position:])
    return "".join(kept)


def _strip_all_comments(texts) -> list[str]:
    return [strip_comments(str(text)) for text in texts]


def pattern_features(texts):
    output = []
    for text in texts:
        lowered = text.lower()
        flags = {name: float(bool(rx.search(lowered))) for name, rx in _COMPILED_SIGNALS}
        flags["line_count"] = min(lowered.count("\n") / 100, 1.0)
        flags["has_http_endpoint"] = float(bool(_HTTP_ENDPOINT_RE.search(lowered)))
        output.append(flags)
    return output


TOKEN_PATTERN = r"(?u)\b\w+\b|==|!=|<=|>=|&&|\|\||[{}()\[\];=+\-*/<>.'\"]"


def _text_features() -> list:
    return [
        ("word", TfidfVectorizer(lowercase=True, token_pattern=TOKEN_PATTERN, ngram_range=(1, 2), min_df=2, max_features=60000, sublinear_tf=True)),
        ("char", TfidfVectorizer(analyzer="char", lowercase=True, ngram_range=(3, 5), min_df=2, max_features=50000, sublinear_tf=True)),
    ]


def _without_comments(features: list) -> Pipeline:
    return Pipeline([("comments", FunctionTransformer(_strip_all_comments)), ("features", FeatureUnion(features))])


def make_text_vectorizer() -> Pipeline:
    """Solo señales textuales; se usa en la ablación para aislar las variables estáticas."""
    return _without_comments(_text_features())


def make_vectorizer() -> Pipeline:
    signals = Pipeline([("flags", FunctionTransformer(pattern_features)), ("dict", DictVectorizer())])
    return _without_comments([*_text_features(), ("signals", signals)])
