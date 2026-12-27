"""Controles ausentes: funciones que reciben un dato de seguridad y nunca lo usan.

`get_invoice(actor, id)` que ignora `actor`, o un `login(user, password)` que no mira
`password`, no contienen ningún patrón peligroso: lo que falta es la comprobación. Aquí se
buscan por estructura (parámetros frente a cuerpo), no por texto.

Python se analiza con `ast`. Para Java, JavaScript, TypeScript y PHP basta localizar la
cabecera y emparejar llaves; ante código que no se entiende, se calla.
"""
from __future__ import annotations

import ast
import re
import warnings
from collections.abc import Iterator
from dataclasses import dataclass, field

BRACE_SUFFIXES = {".java", ".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".php"}
SUFFIXES = {".py", *BRACE_SUFFIXES}

IDENTITY = {
    "actor", "user", "currentuser", "principal", "requester", "caller", "owner", "ownerid",
    "tenant", "tenantid", "authentication",
}
CREDENTIAL = {
    "password", "passwd", "token", "otp", "pin", "captcha", "credentials", "resettoken",
    "resetcode", "verificationcode",
}
INTEGRITY = {"signature", "digest", "checksum", "hmac"}
_CONTROLS = IDENTITY | CREDENTIAL | INTEGRITY | {"code", "session"}

_NOT_FUNCTIONS = {
    "if", "for", "while", "switch", "catch", "return", "else", "do", "try", "new", "throw",
    "synchronized", "with", "match", "foreach", "elseif", "using", "use",
}
# Cuantificadores acotados: el código analizado lo elige el autor del PR.
_HEAD_RE = re.compile(
    r"(?<![\w$])(?P<name>[A-Za-z_$][\w$]{0,99})?\s{0,20}(?:<[^<>()]{0,200}>)?"
    r"\((?P<params>[^()]{0,2000}(?:\([^()]{0,500}\)[^()]{0,1000}){0,30})\)\s{0,20}"
    r"(?::[^{};=()]{1,200}|throws\s[\w.,\s]{1,300})?\s{0,20}(?P<arrow>=>\s{0,20})?\{"
)
# Lo que puede seguir a la llave de cierre de un tipo de retorno: `Promise<{ token: string }> {`.
_AFTER_TYPE_RE = re.compile(r"[\w\s<>\[\]|&.,]{0,200}(?:=>\s{0,20})?\{")
# Comentarios y textos se consumen enteros para que sus llaves no cuenten.
_TOKEN_RE = re.compile(
    r"//[^\n]*|/\*(?:[^*]|\*(?!/))*(?:\*/|\Z)|\"(?:[^\"\\\n]|\\.)*\"|'(?:[^'\\\n]|\\.)*'|"
    r"`(?:[^`\\]|\\.)*`|[{}]",
    re.DOTALL,
)
MAX_BODY = 20_000
MAX_FUNCTIONS = 1_000
# `usuario.password` lee un campo de otro objeto, no el parámetro `password`.
_NAME_RE = re.compile(r"(?:(?<![\w$.])|(?<=\.\.\.))[A-Za-z_$][\w$]*")
_PHP_NAME_RE = re.compile(r"\$(\w+)")
_PROPERTY_RE = re.compile(r"\b(?:public|private|protected|readonly)\s")
# La firma la impone otro: una clase base, o Laravel en sus políticas.
_IMPOSED_RE = re.compile(r"\b(?:record|new)\s+$|@Override\b|#\[\\?Override\]")
_POLICY_RE = re.compile(r"^namespace\s+[\w\\]{0,200}\\Policies\b", re.MULTILINE)
# Un cuerpo que solo falla o devuelve un valor vacío siempre deniega: ignorar el control es seguro.
_DENIES_RE = re.compile(
    r"throw\b.*|return(?:\s+(?:false|null|undefined|0|''|\"\"|\[\s*\]|\{\s*\}|"
    r"(?:Optional|Mono|Flux)\.empty\(\)|(?:List|Set|Map)\.of\(\)))?\s*;?",
    re.IGNORECASE | re.DOTALL,
)
# Usan todos los parámetros sin nombrarlos.
_PHP_REFLECTION_RE = re.compile(r"\b(?:compact|func_get_args|get_defined_vars)\s*\(")
# La función recibe el id de un objeto, o lo lee de la petición.
_ID_NAME_RE = re.compile(r"(?:.*_)?(?:id|uuid)|.*[a-z](?:Id|ID|Uuid|UUID)")
_REQUEST_ID_RE = re.compile(
    r"\breq(?:uest)?\b[^\n;]{0,80}?(?:\b|_)(?:id|uuid)\b|\breq(?:uest)?\b[^\n;]{0,80}?[a-z]I[dD]\b"
)
# Inyecciones que solo garantizan que hay sesión, no que el usuario pueda ver el objeto.
_CURRENT_USER_RE = re.compile(
    r"(?:Depends|Security)\(\s*[\w.]*(?:current_?user|get_user)|\bCurrentUser\b|"
    r"@(?:GetUser|User|AuthUser|AuthenticationPrincipal)\b",
    re.IGNORECASE,
)
# Anotaciones y decoradores que ya comprueban un permiso antes de entrar en la función.
_AUTHORIZED_RE = re.compile(
    r"role|permission|authori[sz]|authorit|secured|owner|admin|polic(?:y|ies)|scope|\bcan",
    re.IGNORECASE,
)
# El cuerpo comprueba el permiso con el usuario de la sesión, sin nombrar el parámetro.
_CHECKED_INSIDE_RE = re.compile(
    r"(?:authori[sz]e|permission|granted)\w{0,40}\s{0,5}\(|\bhas_?(?:role|authority|perm)\w{0,40}\(|"
    r"\bGate::|\bAuth::|\bauth\(\)|\bSecurityContextHolder\b|"
    r"\b(?:req|request|ctx|context|session|g)(?:\(\))?(?:\?\.|\.|->)(?:state\.|auth\.)?user\b",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class Function:
    name: str
    line: int
    body: str
    # Nombre del parámetro -> se usa en el cuerpo.
    params: dict[str, bool]
    # Parámetros que resuelve el framework y su expresión, p. ej. `Depends(get_user)`.
    injected: dict[str, str] = field(default_factory=dict)
    # Decoradores o anotaciones de la función.
    decorators: str = ""


def _normalized(name: str) -> str:
    return name.replace("_", "").lower()


def _has_control(names: list[str]) -> bool:
    return any(_normalized(name) in _CONTROLS for name in names)


def _python_denies(item: ast.stmt) -> bool:
    if isinstance(item, (ast.Pass, ast.Raise)):
        return True
    if isinstance(item, ast.Expr):
        return isinstance(item.value, ast.Constant)
    if not isinstance(item, ast.Return):
        return False
    value = item.value
    if isinstance(value, ast.Constant):
        return not value.value
    if isinstance(value, ast.Dict):
        return not value.keys
    return value is None or (isinstance(value, (ast.List, ast.Tuple)) and not value.elts)


def _python_reads(body: list[ast.stmt]) -> set[str]:
    """Nombres que el cuerpo lee; no cuenta un parámetro que se reemplaza antes de leerlo."""
    replaced: dict[str, tuple[float, float]] = {}
    for item in body:
        # Solo asignaciones sin condición: en una rama, el valor recibido aún puede leerse.
        if isinstance(item, ast.Assign):
            end = (item.value.end_lineno or 0, item.value.end_col_offset or 0)
            for target in item.targets:
                if isinstance(target, ast.Name):
                    replaced.setdefault(target.id, end)
    never = (float("inf"), 0.0)
    return {
        node.id
        for item in body
        for node in ast.walk(item)
        if isinstance(node, ast.Name)
        and not isinstance(node.ctx, ast.Store)
        and (node.lineno, node.col_offset) < replaced.get(node.id, never)
    }


def _python_function(node: ast.FunctionDef | ast.AsyncFunctionDef) -> Function | None:
    arguments = node.args
    positional = [*arguments.posonlyargs, *arguments.args]
    parameters = [*positional, *arguments.kwonlyargs]
    if not _has_control([arg.arg for arg in parameters]):
        return None
    decorators = " ".join(ast.unparse(item) for item in node.decorator_list)
    # pytest pide las fixtures por el nombre del parámetro; no usarlas es normal.
    if node.name.startswith("test") or "fixture" in decorators:
        return None
    body = node.body[1:] if ast.get_docstring(node) else node.body
    # Interfaz, pendiente o denegación: no hay nada que comprobar.
    if all(map(_python_denies, body)):
        return None
    used = _python_reads(body)
    defaults = dict(zip([arg.arg for arg in reversed(positional)], reversed(arguments.defaults)))
    defaults.update(
        (arg.arg, value)
        for arg, value in zip(arguments.kwonlyargs, arguments.kw_defaults)
        if value is not None
    )
    injected = {}
    for arg in parameters:
        source = " ".join(
            ast.unparse(item) for item in (arg.annotation, defaults.get(arg.arg)) if item
        )
        if re.search(r"\b(?:Depends|Security)\(", source) or "CurrentUser" in source:
            injected[arg.arg] = source
    return Function(
        node.name,
        node.lineno,
        "\n".join(ast.unparse(item) for item in body),
        {arg.arg: arg.arg in used or "locals" in used for arg in parameters},
        injected,
        decorators,
    )


def _python_functions(code: str) -> Iterator[Function]:
    try:
        with warnings.catch_warnings():
            # Los avisos de sintaxis son del código analizado, no de VULNMINER.
            warnings.simplefilter("ignore")
            tree = ast.parse(code)
    except (SyntaxError, ValueError, RecursionError, MemoryError):
        return
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        try:
            function = _python_function(node)
        except RecursionError:
            # Expresión demasiado anidada para reconstruirla: solo se omite esta función.
            continue
        if function:
            yield function


def _strip(code: str, *, strings: bool = False) -> str:
    """Quita los comentarios y, si se pide, el contenido de los textos sin interpolación."""

    def replacement(match: re.Match[str]) -> str:
        token = match.group()
        if token.startswith(("//", "/*")):
            return ""
        return token[0] * 2 if strings and token[0] in "\"'" else token

    return _TOKEN_RE.sub(replacement, code)


def _brace_pairs(code: str) -> dict[int, int]:
    """Llave de apertura -> llave de cierre, en una sola pasada e ignorando textos."""
    pairs: dict[int, int] = {}
    stack: list[int] = []
    for match in _TOKEN_RE.finditer(code):
        if match.group() == "{":
            stack.append(match.start())
        elif match.group() == "}" and stack:
            pairs[stack.pop()] = match.start()
    return pairs


def _split_parameters(text: str) -> list[str]:
    parts, depth, start = [], 0, 0
    for index, char in enumerate(text):
        depth += (char in "([{<") - (char in ")]}>")
        if char == "," and depth <= 0:
            parts.append(text[start:index].strip())
            start = index + 1
    return [part for part in (*parts, text[start:].strip()) if part]


def _destructured(text: str) -> list[tuple[str, str]]:
    """Nombres locales de `{ email, password: clave = "" }`."""
    names = []
    for part in _split_parameters(text[1 : text.rfind("}")]):
        # `({ password, ...user }) => user` quita la contraseña a propósito.
        if part.startswith("..."):
            return []
        match = re.fullmatch(r"(?:[\w$]+\s*:\s*)?([A-Za-z_$][\w$]*)\s*(?:=.*)?", part, re.DOTALL)
        if match:
            names.append((match.group(1), ""))
    return names


def _parameter(text: str, suffix: str) -> tuple[str, str] | None:
    """(nombre, decorador que lo inyecta) o None si no es un parámetro con nombre propio."""
    # `private readonly user` en un constructor declara un campo, no un parámetro sin usar.
    if suffix != ".java" and _PROPERTY_RE.search(text):
        return None
    if suffix == ".php":
        match = _PHP_NAME_RE.search(text)
        return (match.group(1), "") if match else None
    decorator = re.match(r"\s*((?:@[\w.]+(?:\([^)]*\))?\s*)*)", text).group(1).strip()
    if suffix == ".java":
        match = re.search(r"[\w>\]]\s+(\w+)$", text)
        principal = "@AuthenticationPrincipal" in decorator
        return (match.group(1), decorator if principal else "") if match else None
    text = text[len(decorator) :].strip()
    match = re.match(r"([A-Za-z_$][\w$]*)", text)
    # `@Body('password') password` lo envía el cliente; no lo resuelve el framework.
    if re.match(r"@(?:Body|Param|Query|Headers?)\b", decorator):
        decorator = ""
    return (match.group(1), decorator) if match else None


def _parameters(text: str, suffix: str) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    for part in _split_parameters(text):
        if part.startswith("{") and suffix not in {".java", ".php"}:
            found.extend(_destructured(part))
        elif item := _parameter(part, suffix):
            found.append(item)
    return found


def _body_bounds(code: str, match: re.Match[str], pairs: dict[int, int]) -> tuple[int, int] | None:
    """Inicio y fin del cuerpo, saltando las llaves que sean del tipo de retorno."""
    start = match.end()
    before = code[match.end("params") + 1 : start - 1].rstrip()
    end = pairs.get(start - 1)
    for _ in range(5):
        if end is None or before[-1:] not in (":", "<", "|", "&", ","):
            break
        following = _AFTER_TYPE_RE.match(code, end + 1)
        # Sin otra llave era la declaración de una interfaz, no una función.
        if not following:
            return None
        start, before = following.end(), following.group()[:-1].rstrip()
        end = pairs.get(start - 1)
    return None if end is None or end - start > MAX_BODY else (start, end)


def _used_names(body: str, suffix: str) -> set[str] | None:
    """Nombres que usa el cuerpo, o None si puede usar cualquiera de sus parámetros."""
    if suffix == ".php":
        return None if _PHP_REFLECTION_RE.search(body) else set(_PHP_NAME_RE.findall(body))
    # «contraseña incorrecta» en un mensaje no es usar la contraseña.
    names = set(_NAME_RE.findall(_strip(body, strings=True)))
    return None if "arguments" in names and suffix != ".java" else names


def _brace_functions(code: str, suffix: str) -> Iterator[Function]:
    if suffix == ".php" and _POLICY_RE.search(code):
        return
    pairs: dict[int, int] | None = None
    line, counted, analyzed = 1, 0, 0
    for match in _HEAD_RE.finditer(code):
        name = match.group("name") or ""
        if name in _NOT_FUNCTIONS:
            continue
        params = _parameters(match.group("params"), suffix)
        if not _has_control([param for param, _ in params]):
            continue
        analyzed += 1
        if analyzed > MAX_FUNCTIONS:
            return
        # Lo que hay desde la instrucción anterior: modificadores y anotaciones.
        before = re.split(r"[;{}]\s*\n", code[max(0, match.start() - 600) : match.start()])[-1]
        if _IMPOSED_RE.search(before):
            continue
        # Un callback anónimo no elige sus parámetros; ignorar uno es normal.
        if name in {"", "function", "async"} and not re.search(r"=\s*(?:async\s*)?$", before):
            continue
        if pairs is None:
            pairs = _brace_pairs(code)
        bounds = _body_bounds(code, match, pairs)
        if bounds is None:
            continue
        body = _strip(code[slice(*bounds)]).strip()
        if not body or _DENIES_RE.fullmatch(body):
            continue
        used = _used_names(body, suffix)
        line += code.count("\n", counted, match.start("params"))
        counted = match.start("params")
        yield Function(
            name,
            line,
            body,
            {param: used is None or param in used for param, _ in params},
            {param: decorator for param, decorator in params if decorator},
            " ".join(re.findall(r"@[^\n]*", before)),
        )


def functions(code: str, suffix: str) -> Iterator[Function]:
    if suffix == ".py":
        yield from _python_functions(code)
    elif suffix in BRACE_SUFFIXES:
        yield from _brace_functions(code, suffix)


def _missing_control(function: Function) -> str | None:
    unused = {
        _normalized(name): name
        for name, used in function.params.items()
        # `_user` es la convención para «sin usar a propósito».
        if not used and not name.startswith("_")
    }
    credentials = set(CREDENTIAL)
    if "newpassword" in map(_normalized, function.params):
        credentials.add("code")
    if re.search(r"log_?out|sign_?out", function.name, re.IGNORECASE):
        credentials.add("session")
    if any(unused[key] not in function.injected for key in unused.keys() & credentials):
        return "credential"
    if unused.keys() & INTEGRITY:
        return "integrity"
    identities = [unused[key] for key in unused.keys() & IDENTITY]
    if not identities:
        return None
    if _CHECKED_INSIDE_RE.search(function.body):
        return None
    by_id = _REQUEST_ID_RE.search(function.body) or any(
        _ID_NAME_RE.fullmatch(name) and _normalized(name) not in IDENTITY
        for name in function.params
    )
    injected = [function.injected.get(name) for name in identities]
    if not all(injected):
        # Los textos no cuentan: `@Get("admin/:id")` nombra una ruta, no un permiso.
        authorized = _AUTHORIZED_RE.search(_strip(function.decorators, strings=True))
        return "identity" if by_id and not authorized else "identity_weak"
    # `Depends(require_roles(...))` ya es el control; solo «hay usuario» no lo es.
    if by_id and any(_CURRENT_USER_RE.search(source) for source in injected):
        return "identity_weak"
    return None


def unused_controls(code: str, suffix: str) -> list[tuple[int, str]]:
    """(línea, tipo) de cada función que ignora un control que recibe, uno por función.

    Tipos: `credential`, `integrity`, `identity` (accede a un objeto por su id) e
    `identity_weak` (no se ve el id, o puede bastar con lo que ya comprobó el framework:
    un usuario inyectado o una anotación de permisos).
    """
    return [
        (function.line, kind)
        for function in functions(code, suffix)
        if (kind := _missing_control(function))
    ]
