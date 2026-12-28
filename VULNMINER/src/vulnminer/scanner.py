"""Lectura de repositorios, descubrimiento de servicios y evaluación ML."""
from __future__ import annotations

import hashlib
import html
import json
import os
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import joblib

try:
    import yaml
except ImportError:  # pragma: no cover - PyYAML es una dependencia declarada
    yaml = None

from . import __version__
from .catalog import (
    API_2023,
    API_CWE,
    CATEGORY_PROBLEMS,
    HIGH_SEVERITY_CATEGORIES,
    OWASP_2025,
    OWASP_CWE,
    REMEDIATION,
)
from .features import SIGNALS, strip_comments
from .policy import SEVERITY_LEVELS
from .rules import Rule, rule_matches

SOURCE_EXTENSIONS = {
    ".py", ".java", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs", ".yml",
    ".yaml", ".properties", ".toml", ".json", ".xml", ".env", ".conf",
    ".ini", ".config", ".go", ".rb", ".php", ".cs", ".kt", ".kts", ".rs",
    ".swift", ".scala", ".sh", ".bash", ".tf", ".c", ".h", ".cc", ".cpp",
    ".hpp", ".csproj", ".sln", ".gradle", ".sbt",
}
# Lenguajes en los que el modelo puede puntuar el archivo completo.
FILE_LEVEL_EXTENSIONS = {
    ".py", ".java", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs", ".go", ".rb",
    ".php", ".cs", ".kt", ".rs", ".swift", ".scala", ".c", ".cc", ".cpp",
}
TEMPLATE_SUFFIX = ".blade.php"
_NAME_LIST_RE = re.compile(r"[({\[][^(){}\[\]]*[)}\]]")
_IMPORT_LINE_RE = re.compile(
    r"\s*(?:(?:from|import|__all__)\b|export\b[^=;]*\bfrom\b)[^;]*;?\s*$"
)
CONFIG_NAMES = {
    "dockerfile", "docker-compose.yml", "docker-compose.yaml", "compose.yml",
    "compose.yaml", "requirements.txt", "package-lock.json", "pom.xml",
    "build.gradle", "build.gradle.kts", "go.mod", "gemfile", "composer.json",
    "cargo.toml", "package.swift", "build.sbt",
}
LOCKFILE_NAMES = {
    "package-lock.json", "npm-shrinkwrap.json", "yarn.lock", "pnpm-lock.yaml",
    "poetry.lock", "pipfile.lock", "cargo.lock", "go.sum", "gradle.lockfile",
    "composer.lock", "gemfile.lock", "packages.lock.json",
}
IGNORE_NAMES = {
    ".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache",
    ".mypy_cache", "dist", "build", "target", "vendor", "site-packages",
    "coverage",
}
SERVICE_MARKERS = {
    "package.json", "pom.xml", "pyproject.toml", "requirements.txt", "go.mod",
    "gemfile", "composer.json", "build.gradle", "build.gradle.kts",
    "cargo.toml", "package.swift", "build.sbt",
}
COMPOSE_NAMES = (
    "docker-compose.yml", "docker-compose.yaml", "compose.yml", "compose.yaml"
)
ROOT_SERVICE = "(raíz)"
IGNORE_FILE = ".vulnminerignore"
MODEL_KEYS = (
    "binary_model", "owasp_model", "owasp_classes", "api_model", "api_classes",
    "warning_threshold", "blocking_threshold",
)
CONTEXT_LINES = 3
SAFE_SIGNALS = {
    "sql_parameterized", "safe_text_sink", "shell_safe", "path_guard",
    "safe_crypto", "owner_check", "auth_check", "resource_limit",
    "security_logging",
}
EVIDENCE_PRIORITY = {
    name: index
    for index, name in enumerate(
        (
            "sql_sink",
            "shell_sink",
            "html_sink",
            "path_sink",
            "weak_crypto",
            "unsafe_deserialization",
            "insecure_tls",
            "hardcoded_secret",
            "mass_assignment",
            "exception_suppressed",
            "debug_enabled",
            "external_request",
            "dependency_source",
        )
    )
}

EVIDENCE = {
    "sql_sink": (89, "Concatenación de datos no confiables en una operación SQL"),
    "sql_parameterized": (None, "Uso de parámetros/consulta preparada observado"),
    "html_sink": (79, "Posible salida HTML con datos de entrada"),
    "safe_text_sink": (None, "Uso de salida de texto o sanitización observado"),
    "shell_sink": (78, "Posible ejecución de comando con datos variables"),
    "shell_safe": (None, "Ejecución de proceso con señales de parametrización observada"),
    "path_sink": (22, "Ruta/archivo construido con datos variables"),
    "path_guard": (None, "Señal de normalización o validación de ruta observada"),
    "weak_crypto": (327, "Algoritmo o modo criptográfico débil mencionado"),
    "safe_crypto": (None, "Primitiva criptográfica moderna mencionada"),
    "unsafe_deserialization": (502, "Deserialización de datos no confiables potencialmente riesgosa"),
    "debug_enabled": (16, "Configuración de depuración, CORS o exposición amplia observada"),
    "external_request": (918, "Solicitud saliente con destino variable observada"),
    "insecure_tls": (295, "Validación de certificados TLS deshabilitada"),
    "hardcoded_secret": (798, "Credencial, secreto o clave potencialmente embebida en el código"),
    "owner_check": (639, "Comprobación de propietario/autorización observada"),
    "auth_check": (287, "Control de autenticación/autorización mencionado"),
    "resource_limit": (770, "Límite de recursos o tiempo observado"),
    "mass_assignment": (915, "Asignación masiva desde propiedades de solicitud observada"),
    "exception_suppressed": (703, "Excepción ignorada o convertida en valor de retorno"),
    "dependency_source": (829, "Referencia de dependencia o artefacto observada"),
    "security_logging": (778, "Registro o auditoría de seguridad mencionados"),
}

TECHNOLOGY_HINTS = {
    "@nestjs/core": "NestJS",
    "express": "Express",
    "fastify": "Fastify",
    "koa": "Koa",
    "next": "Next.js",
    "react": "React",
    "vue": "Vue",
    "typescript": "TypeScript",
    "fastapi": "FastAPI",
    "flask": "Flask",
    "django": "Django",
    "starlette": "Starlette",
    "pyramid": "Pyramid",
    "spring-boot": "Spring Boot",
    "quarkus": "Quarkus",
    "micronaut": "Micronaut",
    "go.mod": "Go",
    "composer.json": "PHP",
    "gemfile": "Ruby",
    "cargo.toml": "Rust",
    "package.swift": "Swift",
    "build.sbt": "Scala",
}
DOCKER_LANGUAGES = {
    "node": "Node.js",
    "python": "Python",
    "openjdk": "Java",
    "temurin": "Java",
    "eclipse-temurin": "Java",
    "amazoncorretto": "Java",
    "golang": "Go",
    "dotnet": "C#/.NET",
    "php": "PHP",
    "ruby": "Ruby",
}


def language(path: Path) -> str:
    return {
        ".py": "Python",
        ".java": "Java",
        ".js": "JavaScript",
        ".jsx": "JavaScript",
        ".mjs": "JavaScript",
        ".cjs": "JavaScript",
        ".ts": "TypeScript",
        ".tsx": "TypeScript",
        ".go": "Go",
        ".rb": "Ruby",
        ".php": "PHP",
        ".cs": "C#",
        ".kt": "Kotlin",
        ".kts": "Kotlin",
        ".rs": "Rust",
        ".swift": "Swift",
        ".scala": "Scala",
        ".sh": "Bash",
        ".bash": "Bash",
        ".tf": "Terraform",
        ".c": "C",
        ".h": "C",
        ".cc": "C++",
        ".cpp": "C++",
        ".hpp": "C++",
        ".csproj": "C#",
        ".sln": "C#",
        ".gradle": "Java",
        ".sbt": "Scala",
    }.get(path.suffix.lower(), "Configuration")


def is_candidate(path: Path) -> bool:
    return path.suffix.lower() in SOURCE_EXTENSIONS or path.name.lower() in CONFIG_NAMES


def _glob_to_regex(pattern: str) -> str:
    parts = []
    index = 0
    while index < len(pattern):
        if pattern.startswith("**/", index):
            parts.append("(?:.*/)?")
            index += 3
        elif pattern.startswith("**", index):
            parts.append(".*")
            index += 2
        elif pattern[index] == "*":
            parts.append("[^/]*")
            index += 1
        elif pattern[index] == "?":
            parts.append("[^/]")
            index += 1
        else:
            parts.append(re.escape(pattern[index]))
            index += 1
    return "".join(parts)


class IgnoreRules:
    """Subconjunto de la sintaxis de .gitignore para excluir rutas del análisis.

    Admite comentarios (#), negación (!), patrones de directorio (terminados en /),
    patrones anclados a la raíz (con / inicial o intermedia), * , ? y **.
    """

    def __init__(self, lines: list[str] | tuple[str, ...] = ()):
        self.rules: list[tuple[re.Pattern[str], bool, bool]] = []
        for raw in lines:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            negate = line.startswith("!")
            if negate:
                line = line[1:]
            directory_only = line.endswith("/")
            body = line.rstrip("/")
            anchored = "/" in body
            body = body.lstrip("/")
            if not body:
                continue
            regex = _glob_to_regex(body)
            if not anchored:
                regex = "(?:.*/)?" + regex
            self.rules.append((re.compile(regex), negate, directory_only))

    @classmethod
    def load(cls, root: Path) -> "IgnoreRules":
        path = Path(root) / IGNORE_FILE
        if not path.is_file():
            return cls()
        return cls(path.read_text(encoding="utf-8").splitlines())

    def matches(self, relative: str, is_dir: bool = False) -> bool:
        parts = [part for part in relative.split("/") if part]
        prefixes = ["/".join(parts[: index + 1]) for index in range(len(parts))]
        last = len(prefixes) - 1
        ignored = False
        for regex, negate, directory_only in self.rules:
            for index, prefix in enumerate(prefixes):
                if directory_only and index == last and not is_dir:
                    continue
                if regex.fullmatch(prefix):
                    ignored = not negate
                    break
        return ignored


def iter_files(
    root: Path,
    output: Path | None = None,
    only_files: list[Path | str] | None = None,
    ignore: IgnoreRules | None = None,
):
    root = root.resolve()
    excluded = output.resolve() if output else None
    if only_files is not None:
        seen: set[Path] = set()
        for value in only_files:
            path = Path(value)
            if not path.is_absolute():
                path = root / path
            try:
                path = path.resolve()
            except OSError:
                continue
            if path in seen:
                continue
            seen.add(path)
            if not path.is_file() or not is_candidate(path):
                continue
            try:
                if path.stat().st_size > 1_000_000:
                    continue
                relative = path.relative_to(root).as_posix()
            except (OSError, ValueError):
                continue
            if excluded and (path == excluded or excluded in path.parents):
                continue
            if ignore and ignore.matches(relative):
                continue
            yield path
        return
    for current, dirs, files in os.walk(root):
        current_path = Path(current)
        current_relative = current_path.relative_to(root).as_posix()
        if current_relative == ".":
            current_relative = ""
        dirs[:] = [
            d
            for d in dirs
            if d.lower() not in IGNORE_NAMES
            and not d.startswith(".")
            and not (ignore and ignore.matches(f"{current_relative}/{d}", is_dir=True))
        ]
        if excluded and (current_path == excluded or excluded in current_path.parents):
            dirs[:] = []
            continue
        for filename in files:
            path = current_path / filename
            if ignore and ignore.matches(f"{current_relative}/{filename}"):
                continue
            try:
                if is_candidate(path) and path.stat().st_size <= 1_000_000:
                    yield path
            except OSError:
                continue


def _directory_names(directory: Path) -> set[str]:
    try:
        return {child.name.lower() for child in directory.iterdir() if child.is_file()}
    except OSError:
        return set()


def _has_service_manifest(directory: Path) -> bool:
    names = _directory_names(directory)
    return bool(names & SERVICE_MARKERS) or any(name.endswith(".csproj") for name in names)


def _is_aggregator(directory: Path) -> bool:
    """Un pom con <modules> o un package.json con workspaces agrupa servicios, no es uno."""
    pom = directory / "pom.xml"
    if pom.is_file():
        text = pom.read_text(encoding="utf-8", errors="replace").lower()
        if "<modules>" in text or "<module>" in text:
            return True
    package = directory / "package.json"
    if package.is_file():
        try:
            payload = json.loads(package.read_text(encoding="utf-8", errors="replace"))
        except (OSError, json.JSONDecodeError):
            payload = {}
        if isinstance(payload, dict) and payload.get("workspaces"):
            return True
    return False


def _compose_mapping(root: Path) -> dict[str, str]:
    """Mapea el directorio de build de cada servicio Compose a su nombre."""
    mapping: dict[str, str] = {}
    for filename in COMPOSE_NAMES:
        compose = root / filename
        if not compose.is_file() or yaml is None:
            continue
        try:
            payload = yaml.safe_load(compose.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            continue
        if not isinstance(payload, dict):
            continue
        services = payload.get("services")
        if not isinstance(services, dict):
            continue
        for service_name, service in services.items():
            if not isinstance(service, dict):
                continue
            build = service.get("build")
            if isinstance(build, str):
                context = build
            elif isinstance(build, dict):
                context = build.get("context") or "."
            else:
                context = None
            if not context or str(context).startswith(("http://", "https://")):
                continue
            directory = (root / str(context)).resolve()
            if directory == root or root in directory.parents:
                mapping[str(directory)] = str(service_name)
    return mapping


def resolve_service(
    path: Path, root: Path, compose_mapping: dict[str, str] | None = None
) -> tuple[str | None, Path | None]:
    """Devuelve (nombre, directorio) del servicio; None si el archivo no pertenece a uno."""
    root = root.resolve()
    compose_mapping = compose_mapping or {}
    current = path.parent.resolve()
    while True:
        mapped = compose_mapping.get(str(current))
        if mapped:
            return mapped, current
        if _has_service_manifest(current):
            if current == root and _is_aggregator(current):
                return None, None
            name = root.name if current == root else current.relative_to(root).as_posix()
            return name, current
        if current == root or root not in current.parents:
            return None, None
        current = current.parent


def service_for(path: Path, root: Path, compose_mapping: dict[str, str] | None = None) -> str | None:
    return resolve_service(path, root, compose_mapping)[0]


def _is_localization_file(path: Path) -> bool:
    return path.suffix.lower() == ".properties" and path.name.lower().startswith("messages")


def _is_lockfile(path: Path) -> bool:
    return path.name.lower() in LOCKFILE_NAMES


def evidence_for(code: str) -> tuple[int, str, int | None] | None:
    return next(iter(evidences_for(code)), None)


def evidences_for(
    code: str, path: Path | None = None
) -> list[tuple[int, str, int | None]]:
    if path is not None:
        candidate = Path(path)
        if _is_localization_file(candidate) or _is_lockfile(candidate):
            return []
    found = []
    for lineno, line in enumerate(code.splitlines(), 1):
        matches = [
            name
            for name, pattern in SIGNALS.items()
            if name not in SAFE_SIGNALS and re.search(pattern, line)
        ]
        if not matches:
            continue
        name = min(matches, key=lambda value: EVIDENCE_PRIORITY.get(value, 999))
        cwe, description = EVIDENCE.get(name, (None, name))
        found.append((lineno, description, cwe))
    return found


def detection_technologies(directory: Path) -> list[str]:
    technologies: set[str] = set()
    package = directory / "package.json"
    if package.is_file():
        technologies.add("Node.js")
        try:
            payload = json.loads(package.read_text(encoding="utf-8", errors="replace"))
        except (OSError, json.JSONDecodeError):
            payload = {}
        dependencies: dict[str, object] = {}
        for key in ("dependencies", "devDependencies", "peerDependencies"):
            value = payload.get(key) if isinstance(payload, dict) else None
            if isinstance(value, dict):
                dependencies.update(value)
        lowered = " ".join(str(name).lower() for name in dependencies)
        for hint, label in TECHNOLOGY_HINTS.items():
            if hint in lowered:
                technologies.add(label)
    for filename in ("pom.xml", "build.gradle", "build.gradle.kts"):
        manifest = directory / filename
        if manifest.is_file():
            text = manifest.read_text(encoding="utf-8", errors="replace").lower()
            if filename.startswith("pom") or "spring" in text or "java" in text:
                technologies.add("Java")
            for hint, label in TECHNOLOGY_HINTS.items():
                if hint in text:
                    technologies.add(label)
    for filename in ("requirements.txt", "pyproject.toml", "Pipfile"):
        manifest = directory / filename
        if manifest.is_file():
            technologies.add("Python")
            text = manifest.read_text(encoding="utf-8", errors="replace").lower()
            for hint, label in TECHNOLOGY_HINTS.items():
                if hint in text:
                    technologies.add(label)
    for filename in ("go.mod", "composer.json", "Gemfile", "Cargo.toml", "Package.swift", "build.sbt"):
        if (directory / filename).is_file():
            technologies.add(TECHNOLOGY_HINTS.get(filename.lower(), filename.split(".")[0]))
    if any(directory.glob("*.csproj")):
        technologies.add("C#/.NET")
    dockerfile = directory / "Dockerfile"
    if dockerfile.is_file():
        text = dockerfile.read_text(encoding="utf-8", errors="replace")
        for line in text.splitlines():
            if line.strip().upper().startswith("FROM "):
                image = line.split()[1].lower()
                for hint, label in DOCKER_LANGUAGES.items():
                    if hint in image:
                        technologies.add(label)
                break
    return sorted(technologies)


def vulnerable_probabilities(model, texts: list[str]) -> list[float]:
    column = list(model.named_steps["classifier"].classes_).index("vulnerable")
    return [float(row[column]) for row in model.predict_proba(texts)]


def _multilabel(model, code: str, classes: list[str], threshold: float) -> list[dict]:
    probabilities = model.predict_proba([code])[0]
    predicted = [
        {
            "code": category,
            "name": (API_2023 if category.startswith("API") else OWASP_2025).get(category, category),
            "confidence": float(probability),
        }
        for category, probability in zip(classes, probabilities)
        if float(probability) >= threshold
    ]
    return sorted(predicted, key=lambda item: -item["confidence"])


def _predict_categories(bundle: dict, chunk: str) -> tuple[list[dict], list[dict]]:
    default_threshold = float(bundle.get("category_threshold", 0.4))
    owasp_threshold = float(bundle.get("owasp_threshold", default_threshold))
    api_threshold = float(bundle.get("api_threshold", default_threshold))
    return (
        _multilabel(bundle["owasp_model"], chunk, bundle["owasp_classes"], owasp_threshold),
        _multilabel(bundle["api_model"], chunk, bundle["api_classes"], api_threshold),
    )


def _consistent_categories(
    items: list[dict], cwe: int | None, mapping: dict[int, tuple[str, ...]], standard: str
) -> list[dict]:
    if cwe is None:
        return items
    allowed = set(mapping.get(int(cwe), ()))
    if allowed:
        return [item for item in items if item["code"] in allowed]
    if standard == "api" and int(cwe) in OWASP_CWE:
        return []
    return items


def _problem_text(combined: list[dict], clue: str) -> str:
    descriptions = list(
        dict.fromkeys(
            CATEGORY_PROBLEMS.get(item["code"], item["name"]) for item in combined[:2]
        )
    )
    return " ".join(descriptions) if descriptions else clue


def _severity(
    combined: list[dict], probability: float, blocking_threshold: float
) -> tuple[str, str]:
    if not combined:
        return (
            "low",
            "Sin categoría OWASP asignada; severidad baja usada solo como marcador de "
            "revisión manual, no como estimación de impacto.",
        )
    if probability < blocking_threshold:
        return (
            "low",
            f"El modelo puntúa {probability:.2f}, por debajo del umbral de bloqueo "
            f"({blocking_threshold:.2f}); severidad baja, independientemente de la categoría "
            "predicha.",
        )
    codes = ", ".join(item["code"] for item in combined)
    value = "high" if any(item["code"] in HIGH_SEVERITY_CATEGORIES for item in combined) else "medium"
    return value, (
        f"Estimación didáctica por categorías {codes}; no es CVSS ni la probabilidad "
        "del modelo."
    )


def _model_finding(
    bundle: dict, chunk: str, clue: str, cwe: int | None, line: int | None, standards: set[str]
) -> dict | None:
    """Hallazgo del clasificador sobre un fragmento, o None si no lo considera vulnerable."""
    probability = vulnerable_probabilities(bundle["binary_model"], [chunk])[0]
    if probability < bundle["warning_threshold"]:
        return None
    owasp, api = _predict_categories(bundle, chunk)
    owasp = _consistent_categories(owasp, cwe, OWASP_CWE, "owasp") if "owasp2025" in standards else []
    api = _consistent_categories(api, cwe, API_CWE, "api") if "api2023" in standards else []
    combined = sorted(owasp + api, key=lambda item: -item["confidence"])
    severity, severity_basis = _severity(combined, probability, bundle["blocking_threshold"])
    return {
        "line": line,
        "clue": clue,
        "cwe": cwe,
        "probability": probability,
        "owasp": owasp,
        "api": api,
        "combined": combined,
        "severity": severity,
        "severity_basis": severity_basis,
        "basis": (
            "Modelo supervisado sobre ventana de contexto; evidencia estática "
            "y consistencia CWE-OWASP."
            if cwe
            else "Modelo supervisado sobre ventana de contexto; evidencia estática."
        ),
    }


def _rule_finding(bundle: dict, chunk: str, line: int, rule: Rule, standards: set[str]) -> dict:
    """Hallazgo de una regla directa; la probabilidad del modelo queda como referencia."""
    owasp, api = (
        [{"code": code, "name": catalog[code], "confidence": None} for code in codes]
        if standard in standards
        else []
        for standard, codes, catalog in (
            ("owasp2025", rule.owasp, OWASP_2025),
            ("api2023", rule.api, API_2023),
        )
    )
    return {
        "line": line,
        "clue": rule.description,
        "cwe": rule.cwe,
        "probability": vulnerable_probabilities(bundle["binary_model"], [chunk])[0],
        "owasp": owasp,
        "api": api,
        "combined": owasp + api,
        "severity": rule.severity,
        "severity_basis": (
            f"Severidad fija de la regla «{rule.name}»; no es CVSS ni la probabilidad "
            "del modelo."
        ),
        "basis": f"Regla directa «{rule.name}»: no depende del modelo.",
    }


def _window(lines: list[str], line: int) -> str:
    return "\n".join(lines[max(0, line - 1 - CONTEXT_LINES) : line + CONTEXT_LINES])


def _has_logic(code: str, file: Path) -> bool:
    """Si vale la pena puntuar el archivo entero: ni plantillas ni archivos que solo importan."""
    if file.suffix.lower() not in FILE_LEVEL_EXTENSIONS or file.name.endswith(TEMPLATE_SUFFIX):
        return False
    lines = _NAME_LIST_RE.sub("", strip_comments(code)).splitlines()
    return any(line.strip() and not _IMPORT_LINE_RE.match(line) for line in lines)


def _most_suspicious_line(bundle: dict, lines: list[str]) -> int:
    """Por dónde empezar a revisar: la línea que más pesa en la ventana con mayor puntaje."""
    model = bundle["binary_model"]
    with_code = [number for number, line in enumerate(lines, 1) if line.strip()]
    centers = with_code[:: CONTEXT_LINES + 1]
    scores = vulnerable_probabilities(model, [_window(lines, center) for center in centers])
    center = centers[scores.index(max(scores))]
    zone = [number for number in with_code if abs(number - center) <= CONTEXT_LINES]
    without_line = vulnerable_probabilities(
        model,
        ["\n".join(lines[other - 1] for other in zone if other != number) for number in zone],
    )
    return zone[without_line.index(min(without_line))]


def _file_finding(bundle: dict, code: str, standards: set[str]) -> dict | None:
    """Hallazgo del modelo sobre el archivo completo, para fallos que ninguna línea delata."""
    item = _model_finding(
        bundle,
        code,
        "El archivo completo se parece a código vulnerable; la línea es la que más pesa en el "
        "puntaje, no un fallo confirmado.",
        None,
        None,
        standards,
    )
    if item is None:
        return None
    return {
        **item,
        "line": _most_suspicious_line(bundle, strip_comments(code).splitlines()),
        "basis": "Modelo supervisado sobre el archivo completo.",
    }


def analyze_code(
    bundle: dict, code: str, file: Path, standards: set[str] | None = None
) -> list[dict]:
    """Decide qué se reporta de un archivo: líneas con evidencia, reglas y archivo completo."""
    standards = standards or {"owasp2025", "api2023"}
    if _is_localization_file(file) or _is_lockfile(file):
        return []
    lines = code.splitlines()
    found: dict[int, dict] = {}
    for line, clue, cwe in evidences_for(code, file)[:100]:
        item = _model_finding(bundle, _window(lines, line), clue, cwe, line, standards)
        if item:
            found[line] = item
    for line, rule in rule_matches(code, file.suffix)[:100]:
        current = found.get(line)
        # Un hallazgo por línea: gana el de mayor severidad y, si empatan, el del modelo.
        if current is None or SEVERITY_LEVELS.index(current["severity"]) < SEVERITY_LEVELS.index(
            rule.severity
        ):
            found[line] = _rule_finding(bundle, _window(lines, line), line, rule, standards)
    if all(item["severity"] == "low" for item in found.values()) and _has_logic(code, file):
        item = _file_finding(bundle, code, standards)
        # Junto a otros avisos, un aviso de archivo completo no añade nada; un bloqueo sí.
        if item and (not found or item["severity"] != "low"):
            found[item["line"]] = item
    return [found[line] for line in sorted(found)]


def scan(
    root: Path,
    model_path: Path,
    standards: set[str] | None = None,
    output: Path | None = None,
    only_files: list[Path | str] | None = None,
    pr_metadata: dict | None = None,
) -> dict:
    root = Path(root).resolve()
    if not root.is_dir():
        raise NotADirectoryError(f"No existe el directorio del proyecto: {root}")
    model_path = Path(model_path)
    if not model_path.is_file():
        raise FileNotFoundError(
            f"Modelo entrenado no encontrado: {model_path}; ejecute scripts/train.py "
            "una vez o indique --model/VULNMINER_MODEL."
        )
    try:
        bundle = joblib.load(model_path)
    except Exception as exc:  # noqa: BLE001 - el mensaje debe orientar al usuario
        detail = str(exc).strip() or f"archivo vacío o dañado ({exc.__class__.__name__})"
        raise RuntimeError(
            f"No se pudo cargar el modelo {model_path}: {detail}. "
            "Verifique la versión de scikit-learn o reentrene el modelo."
        ) from exc
    missing = [key for key in MODEL_KEYS if not isinstance(bundle, dict) or key not in bundle]
    if missing:
        raise RuntimeError(
            f"El modelo {model_path} no es un bundle de VULNMINER válido; "
            f"faltan: {', '.join(missing)}."
        )

    standards = standards or {"owasp2025", "api2023"}
    compose_mapping = _compose_mapping(root)
    files = list(iter_files(root, output, only_files, IgnoreRules.load(root)))
    findings: list[dict] = []
    service_dirs: dict[str, Path] = {}
    service_files: Counter[str] = Counter()
    technologies_cache: dict[str, list[str]] = {}

    for file in files:
        try:
            code = file.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        service_name, service_dir = resolve_service(file, root, compose_mapping)
        if service_name is None:
            service_name = ROOT_SERVICE
            service_dir = root
        service_dirs.setdefault(service_name, service_dir)
        service_files[service_name] += 1
        lines = code.splitlines()
        rel = file.relative_to(root).as_posix()
        for item in analyze_code(bundle, code, file, standards):
            location, clue, cwe = item["line"], item["clue"], item["cwe"]
            owasp, api = item["owasp"], item["api"]
            combined = item["combined"]
            assigned = bool(combined)
            key = f"{rel}:{location or 'archivo'}:{','.join(value['code'] for value in combined)}"
            finding_id = hashlib.sha1(key.encode()).hexdigest()[:12].upper()
            severity, severity_basis = item["severity"], item["severity_basis"]
            recommendations = list(
                dict.fromkeys(REMEDIATION[value["code"]] for value in combined)
            )
            findings.append(
                {
                    "id": finding_id,
                    "microservice": service_name,
                    "file": rel,
                    "language": language(file),
                    "line": location,
                    "problem": _problem_text(combined, clue),
                    "cwe": f"CWE-{cwe}" if cwe else None,
                    "evidence": {
                        "description": clue,
                        "line_excerpt": (
                            lines[location - 1].strip()[:500]
                            if location and lines
                            else ""
                        ),
                        "cwe": f"CWE-{cwe}" if cwe else None,
                    },
                    "owasp_top10_2025": owasp,
                    "owasp_api_2023": api,
                    "confidence": round(item["probability"], 4),
                    "category_confidence": round(
                        max((value["confidence"] or 0.0 for value in combined), default=0.0), 4
                    ),
                    "severity_estimate": severity,
                    "severity_basis": severity_basis,
                    "recommendations": recommendations
                    or ["Revisar manualmente el contexto del código y validar la ruta de datos."],
                    "status": (
                        "requires_manual_review" if assigned else "unclassified_review_required"
                    ),
                    "classification_basis": item["basis"],
                }
            )

    evaluated_owasp = bundle.get("evaluated_owasp", bundle.get("owasp_classes", []))
    not_evaluated_owasp = bundle.get(
        "not_evaluated_owasp", [code for code in OWASP_2025 if code not in evaluated_owasp]
    )
    evaluated_api = bundle.get("evaluated_api", bundle.get("api_classes", []))
    not_evaluated_api = bundle.get(
        "not_evaluated_api", [code for code in API_2023 if code not in evaluated_api]
    )
    support_notice = (
        f"OWASP Top 10:2025 evaluadas ({len(evaluated_owasp)}/10): "
        f"{', '.join(evaluated_owasp) or 'ninguna'} | No evaluadas: "
        f"{', '.join(not_evaluated_owasp) or 'ninguna'}. "
        f"OWASP API Security 2023 evaluadas ({len(evaluated_api)}/10): "
        f"{', '.join(evaluated_api) or 'ninguna'} | No evaluadas: "
        f"{', '.join(not_evaluated_api) or 'ninguna'}. "
        "Las reglas directas pueden señalar otras categorías."
    )
    demonstrated = {
        "owasp_top10_2025": dict(
            Counter(
                item["code"]
                for finding in findings
                for item in finding["owasp_top10_2025"]
            )
        ),
        "owasp_api_2023": dict(
            Counter(
                item["code"]
                for finding in findings
                for item in finding["owasp_api_2023"]
            )
        ),
    }
    services_payload = []
    for name, directory in sorted(service_dirs.items()):
        if name == ROOT_SERVICE:
            continue
        if name not in technologies_cache:
            technologies_cache[name] = detection_technologies(directory)
        services_payload.append(
            {
                "name": name,
                "path": directory.relative_to(root).as_posix() or ".",
                "files": int(service_files[name]),
                "technologies": technologies_cache[name],
            }
        )
    model_keys = (
        "selected_binary_model",
        "selected_binary_hyperparameters",
        "selected_owasp_model",
        "selected_owasp_hyperparameters",
        "selected_api_model",
        "selected_api_hyperparameters",
        "owasp_threshold",
        "api_threshold",
        "warning_threshold",
        "blocking_threshold",
        "sklearn_version",
        "dataset_sha256",
        "splits_sha256",
        "real_code_sha256",
        "generated_at",
        "seed",
        "excluded_categories",
    )
    return {
        "tool": "VULNMINER",
        "version": __version__,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project_root": str(root),
        "project_name": root.name,
        "pr": pr_metadata or {},
        "standards": sorted(standards),
        "summary": {
            "microservices": len(services_payload),
            "files_analyzed": len(files),
            "potential_findings": len(findings),
            "categories_demonstrated": demonstrated,
        },
        "services": services_payload,
        "category_coverage": {
            "owasp_top10_2025": {
                "evaluated": evaluated_owasp,
                "not_evaluated": not_evaluated_owasp,
                "demonstrated": demonstrated["owasp_top10_2025"],
            },
            "owasp_api_2023": {
                "evaluated": evaluated_api,
                "not_evaluated": not_evaluated_api,
                "demonstrated": demonstrated["owasp_api_2023"],
            },
        },
        "support_notice": support_notice,
        "model_metadata": {key: bundle.get(key) for key in model_keys},
        "findings": findings,
    }


def _escape(value: object) -> str:
    return html.escape(str(value))


def _table(headers: list[str], rows: list[list[object]]) -> str:
    head = "".join(f"<th>{_escape(header)}</th>" for header in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in rows
    )
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def _category_table(report: dict) -> str:
    rows: list[list[object]] = []
    for key, catalog in (
        ("owasp_top10_2025", OWASP_2025),
        ("owasp_api_2023", API_2023),
    ):
        coverage = report["category_coverage"][key]
        demonstrated = coverage.get("demonstrated", {})
        for code, name in catalog.items():
            status = "evaluada" if code in coverage["evaluated"] else "no evaluada"
            if status == "no evaluada" and demonstrated.get(code):
                status = "no evaluada; señalada por regla directa"
            rows.append(
                [
                    _escape(code),
                    _escape(name),
                    status,
                    int(demonstrated.get(code, 0)),
                ]
            )
    return _table(["Categoría", "Nombre", "Estado", "Hallazgos"], rows)


def _result_summary(report: dict) -> tuple[str, str] | None:
    """Estado del PR según la política de bloqueo, si el reporte la incluye."""
    result = report.get("result")
    if not result:
        return None
    status = result.get("status")
    policy = result.get("policy") or "—"
    if status == "error":
        return "error", (
            "El análisis no se completó y el PR queda bloqueado: "
            f"{result.get('error') or 'motivo no informado'}"
        )
    if status == "blocked":
        return "bloqueado", (
            f"{result.get('blocking_findings', 0)} hallazgo(s) bloquean el PR según la "
            f"política «{policy}»."
        )
    return "aprobado", f"Ningún hallazgo bloquea el PR según la política «{policy}»."


def _service_findings(report: dict, service: str) -> list[dict]:
    return [item for item in report["findings"] if item["microservice"] == service]


def _finding_table(findings: list[dict]) -> str:
    rows = []
    for item in findings:
        line = item.get("line")
        location = f"{item['file']}:{line}" if line else item["file"]
        owasp = ", ".join(value["code"] for value in item["owasp_top10_2025"]) or "—"
        api = ", ".join(value["code"] for value in item["owasp_api_2023"]) or "—"
        severity = item["severity_estimate"]
        severity_cell = (
            f"<strong class='sev sev-{_escape(severity)}'>{_escape(severity)}</strong>"
            f"<br><small>{_escape(item['severity_basis'])}</small>"
        )
        if item.get("blocking"):
            severity_cell += "<br><strong>Bloquea el PR</strong>"
        evidence = f"{_escape(item['evidence']['description'])}"
        if item["evidence"].get("line_excerpt"):
            evidence += f"<pre>{_escape(item['evidence']['line_excerpt'])}</pre>"
        rows.append(
            [
                _escape(item["id"]),
                _escape(location),
                _escape(item["problem"]),
                _escape(owasp),
                _escape(api),
                _escape(item.get("cwe") or "—"),
                f"{item['confidence']:.2f}",
                severity_cell,
                _escape(item["status"]),
                evidence,
                _escape("; ".join(item["recommendations"])),
            ]
        )
    return _table(
        [
            "ID",
            "Archivo:línea",
            "Problema",
            "OWASP 2025",
            "OWASP API 2023",
            "CWE",
            "Confianza",
            "Severidad y base",
            "Estado",
            "Evidencia",
            "Recomendación",
        ],
        rows,
    )


def _html_error_document(outcome: tuple[str, str]) -> str:
    return "\n".join(
        [
            "<!doctype html><html lang='es'><head><meta charset='utf-8'>",
            "<meta name='viewport' content='width=device-width'>",
            "<title>VULNMINER - Reporte de análisis</title>",
            "<style>body{font:15px system-ui,sans-serif;margin:2rem;color:#172033}"
            ".result{padding:12px;border-left:4px solid #b91c1c;background:#fdecec}</style>",
            "</head><body>",
            "<h1>VULNMINER — análisis de seguridad</h1>",
            f"<p class='result'><strong>Resultado: {_escape(outcome[0])}.</strong> "
            f"{_escape(outcome[1])}</p>",
            "</body></html>",
        ]
    )


def _html_document(report: dict) -> str:
    outcome = _result_summary(report)
    if outcome and outcome[0] == "error":
        return _html_error_document(outcome)
    services = report.get("services") or []
    finding_services = sorted({item["microservice"] for item in report["findings"]})
    service_names = [service["name"] for service in services]
    for name in finding_services:
        if name not in service_names:
            services.append(
                {"name": name, "path": "", "files": 0, "technologies": []}
            )
            service_names.append(name)
    service_rows = [
        [
            _escape(service["name"]),
            _escape(service["path"] or "—"),
            int(service["files"]),
            _escape(", ".join(service["technologies"]) or "—"),
        ]
        for service in services
    ]
    summary = report["summary"]
    demonstrated = summary.get("categories_demonstrated", {})
    sections = []
    for service in services:
        findings = _service_findings(report, service["name"])
        if not findings:
            continue
        sections.append(
            f"<section id='servicio-{_escape(service['name'])}'>"
            f"<h2>{_escape(service['name'])}</h2>"
            f"<p>{len(findings)} hallazgo(s) potencial(es).</p>"
            f"{_finding_table(findings)}</section>"
        )
    css = """
body{font:15px system-ui,sans-serif;margin:2rem;color:#172033;background:#fbfcfe}
h1{color:#12315a;margin-bottom:.2rem}h2{color:#12315a;margin-top:2rem}
.cards{display:flex;gap:1rem;flex-wrap:wrap;margin:1rem 0}
.card{background:#edf2f8;border-radius:8px;padding:1rem 1.2rem;min-width:150px}
.card strong{display:block;font-size:1.7rem;color:#12315a}
table{border-collapse:collapse;width:100%;font-size:12.5px;margin:.6rem 0}
th,td{border:1px solid #ccd4df;padding:7px;text-align:left;vertical-align:top}
th{background:#edf2f8}pre{white-space:pre-wrap;background:#f5f7fa;padding:6px;margin:4px 0}
.notice{background:#fff7da;padding:12px;border-left:4px solid #d79b00}
.sev{text-transform:uppercase}.sev-high{color:#b91c1c}.sev-medium{color:#b45309}.sev-low{color:#0f766e}
small{color:#475569}
.result{padding:12px;border-left:4px solid #0f766e;background:#e8f5f2}
.result-bloqueado{border-color:#b91c1c;background:#fdecec}
"""
    body = [
        "<!doctype html><html lang='es'><head><meta charset='utf-8'>",
        "<meta name='viewport' content='width=device-width'>",
        "<title>VULNMINER - Reporte de análisis</title>",
        f"<style>{css}</style></head><body>",
        "<h1>VULNMINER — análisis de seguridad</h1>",
        f"<p>Proyecto: <strong>{_escape(report.get('project_name') or report['project_root'])}</strong> "
        f"({_escape(report['project_root'])})</p>",
        (
            f"<p class='result result-{_escape(outcome[0])}'><strong>Resultado: "
            f"{_escape(outcome[0])}.</strong> {_escape(outcome[1])}</p>"
            if outcome
            else ""
        ),
        "<div class='cards'>",
        f"<div class='card'><strong>{summary['microservices']}</strong>microservicios</div>",
        f"<div class='card'><strong>{summary['files_analyzed']}</strong>archivos analizados</div>",
        f"<div class='card'><strong>{summary['potential_findings']}</strong>hallazgos potenciales</div>",
        f"<div class='card'><strong>{len(demonstrated.get('owasp_top10_2025', {}))}</strong>categorías OWASP 2025 demostradas</div>",
        f"<div class='card'><strong>{len(demonstrated.get('owasp_api_2023', {}))}</strong>categorías API 2023 demostradas</div>",
        "</div>",
        "<h2>Categorías demostradas en este análisis</h2>",
        f"<p>OWASP Top 10:2025: {_escape(', '.join(demonstrated.get('owasp_top10_2025', {})) or '—')}<br>"
        f"OWASP API Security 2023: {_escape(', '.join(demonstrated.get('owasp_api_2023', {})) or '—')}</p>",
        f"<p class='notice'>{_escape(report['support_notice'])}</p>",
        "<h2>Microservicios y tecnologías</h2>",
        _table(["Servicio", "Ruta", "Archivos", "Tecnologías"], service_rows),
        "<h2>Cobertura OWASP</h2>",
        _category_table(report),
        *sections,
        "<hr><p><small>Los hallazgos son potenciales y requieren verificación manual. "
        "La confianza del modelo no equivale a severidad.</small></p>",
        "</body></html>",
    ]
    return "\n".join(body)


def _markdown_escape(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def _markdown_code(value: object) -> str:
    text = str(value).replace("~~~", "''")
    return f"~~~text\n{text}\n~~~"


def _markdown_document(report: dict) -> str:
    pr = report.get("pr") or {}
    author = str(pr.get("author") or "").strip()
    number = str(pr.get("number") or "").strip()
    title = str(pr.get("title") or "").strip()
    if author:
        headline = f"La solicitud/PR de @{author} ha sido analizada."
    else:
        headline = "La solicitud/PR ha sido analizada."
    if number:
        headline += f" (#{number})"
    if title:
        headline += f" — {_markdown_escape(title)}"
    outcome = _result_summary(report)
    result_line = (
        f"**Resultado: {outcome[0]}.** {_markdown_escape(_escape(outcome[1]))}"
        if outcome
        else ""
    )
    if outcome and outcome[0] == "error":
        return "\n".join(
            [
                "<!-- vulnminer-pr-comment -->",
                "# VULNMINER — análisis de seguridad del PR",
                "",
                headline,
                "",
                result_line,
                "",
            ]
        )
    summary = report["summary"]
    demonstrated = summary.get("categories_demonstrated", {})
    findings = report["findings"]
    lines = [
        "<!-- vulnminer-pr-comment -->",
        "# VULNMINER — análisis de seguridad del PR",
        "",
        headline,
        "",
        *([result_line, ""] if result_line else []),
        "| Métrica | Valor |",
        "|---|---:|",
        f"| Microservicios | {summary['microservices']} |",
        f"| Archivos analizados | {summary['files_analyzed']} |",
        f"| Hallazgos potenciales | {summary['potential_findings']} |",
        f"| OWASP 2025 demostradas | {len(demonstrated.get('owasp_top10_2025', {}))}/10 |",
        f"| API 2023 demostradas | {len(demonstrated.get('owasp_api_2023', {}))}/10 |",
        "",
        _escape(report.get("support_notice", "")),
        "",
        "> Los hallazgos son candidatos: requieren verificación manual. La confianza no "
        "equivale a severidad.",
        "",
    ]
    if not findings:
        lines.extend(["No se encontraron candidatos en los archivos modificados.", ""])
    # Solo caben 20: primero los más severos, que son los que bloquean el PR.
    findings = sorted(
        findings, key=lambda item: -SEVERITY_LEVELS.index(item["severity_estimate"])
    )
    for index, finding in enumerate(findings[:20], 1):
        line = finding.get("line")
        location = f"{finding['file']}:{line}" if line else finding["file"]
        owasp = ", ".join(item["code"] for item in finding["owasp_top10_2025"]) or "—"
        api = ", ".join(item["code"] for item in finding["owasp_api_2023"]) or "—"
        lines.extend(
            [
                f"### {index}. `{finding['microservice']}` — `{location}`",
                "",
                f"- **Problema:** {_markdown_escape(finding['problem'])}",
                f"- **OWASP Top 10:2025:** {_markdown_escape(owasp)}",
                f"- **OWASP API 2023:** {_markdown_escape(api)}",
                f"- **CWE:** {_markdown_escape(finding.get('cwe') or '—')}",
                f"- **Confianza del modelo:** {finding['confidence']:.2f}",
                f"- **Severidad estimada:** {_markdown_escape(finding['severity_estimate'])} — "
                f"{_markdown_escape(finding['severity_basis'])}",
                f"- **Estado:** {_markdown_escape(finding['status'])}",
                *(
                    [f"- **Bloquea el PR:** {'sí' if finding['blocking'] else 'no'}"]
                    if "blocking" in finding
                    else []
                ),
                "",
                f"**Evidencia:** {_markdown_escape(finding['evidence']['description'])}",
            ]
        )
        excerpt = finding["evidence"].get("line_excerpt")
        if excerpt:
            lines.extend(["", _markdown_code(excerpt)])
        lines.extend(
            [
                "",
                f"**Recomendación:** {_markdown_escape('; '.join(finding['recommendations']))}",
                "",
            ]
        )
    if len(findings) > 20:
        lines.append(
            f"_Se muestran 20 de {len(findings)} hallazgos; el resto está en `analysis.json`._"
        )
        lines.append("")
    document = "\n".join(lines)
    if len(document) > 60_000:
        document = (
            document[:60_000].rsplit("\n", 1)[0]
            + "\n\n_Comentario truncado por longitud; consulte los artefactos adjuntos._\n"
        )
    return document


def write_reports(report: dict, output: Path, formats: set[str]) -> list[Path]:
    output.mkdir(parents=True, exist_ok=True)
    written = []
    if "json" in formats:
        target = output / "analysis.json"
        target.write_text(
            json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        written.append(target)
    if "html" in formats:
        target = output / "analysis.html"
        target.write_text(_html_document(report), encoding="utf-8")
        written.append(target)
    if "markdown" in formats or "md" in formats:
        target = output / "analysis.md"
        target.write_text(_markdown_document(report), encoding="utf-8")
        written.append(target)
    return written
