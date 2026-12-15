#!/usr/bin/env python3
"""Validación final de seguridad: protección de dev, test y main (sección 5.6).

Consulta con `gh api`, en solo lectura, las reglas activas de cada rama principal
y comprueba que:

- no se pueden borrar ni recibir push forzado;
- toda integración entra por PR, con revisión de CODEOWNERS;
- se exigen los checks de su etapa (contrato 5), emitidos por GitHub Actions;
- ningún ruleset que las protege admite bypass, cuando el token puede verlo.

    python3 ci/check_branch_protection.py --repository owner/repo

gh usa la sesión local o, en GitHub Actions, el token de GH_TOKEN.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys

REPOSITORY_RE = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
# App de GitHub Actions: un check requerido sin ella lo podría marcar como
# exitoso cualquiera con permiso de escritura mediante la API de estados.
GITHUB_ACTIONS_APP_ID = 15368

DEV_CHECKS = [
    "branch-policy",
    "build",
    "vulnminer",
    "secret-scan",
    "unit-tests",
    "integration-tests",
    "merge-gate",
]
TEST_CHECKS = [*DEV_CHECKS, "functional-tests", "api-tests", "authz-tests"]
REQUIRED_CHECKS = {
    "dev": DEV_CHECKS,
    "test": TEST_CHECKS,
    "main": [*TEST_CHECKS, "final-security"],
}
REQUIRED_RULES = {
    "deletion": "impide borrar la rama",
    "non_fast_forward": "impide el push forzado",
    "pull_request": "exige PR",
    "required_status_checks": "exige los checks de la etapa",
}


def rule_problems(branch: str, rules: list[dict]) -> list[str]:
    """Problemas de las reglas activas de una rama (respuesta de /rules/branches)."""
    problems = []
    types = {rule["type"] for rule in rules}
    for rule_type, purpose in REQUIRED_RULES.items():
        if rule_type not in types:
            problems.append(f"{branch}: falta la regla {rule_type}, que {purpose}")
    pull_requests = [rule for rule in rules if rule["type"] == "pull_request"]
    if pull_requests and not any(
        rule.get("parameters", {}).get("require_code_owner_review") for rule in pull_requests
    ):
        problems.append(f"{branch}: el PR no exige la revisión de CODEOWNERS")
    contexts: dict[str, set] = {}
    for rule in rules:
        if rule["type"] != "required_status_checks":
            continue
        for check in rule.get("parameters", {}).get("required_status_checks", []):
            contexts.setdefault(check["context"], set()).add(check.get("integration_id"))
    for name in REQUIRED_CHECKS[branch]:
        if name not in contexts:
            problems.append(f"{branch}: el check {name} no es obligatorio")
        elif GITHUB_ACTIONS_APP_ID not in contexts[name]:
            problems.append(f"{branch}: el check {name} no está ligado a GitHub Actions")
    return problems


def bypass_problems(ruleset: dict) -> list[str]:
    """Problemas de un ruleset; None en bypass_actors significa que no es visible."""
    actors = ruleset.get("bypass_actors")
    if actors:
        return [f"el ruleset {ruleset.get('name')} permite bypass a {len(actors)} actor(es)"]
    return []


def _get(path: str) -> object:
    """GET de la API de GitHub; gh resuelve la autenticación."""
    try:
        result = subprocess.run(
            ["gh", "api", path], capture_output=True, text=True, check=True, timeout=60
        )
    except subprocess.CalledProcessError as exc:
        raise RuntimeError(f"gh api {path}: {exc.stderr.strip() or exc}") from exc
    return json.loads(result.stdout)


def main(argv: list[str] | None = None) -> int:
    cli = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    cli.add_argument("--repository", required=True, help="owner/repo")
    args = cli.parse_args(argv)
    if not REPOSITORY_RE.fullmatch(args.repository):
        cli.error(f"repositorio no válido: {args.repository}")
    problems: list[str] = []
    ruleset_ids: set[int] = set()
    try:
        for branch in REQUIRED_CHECKS:
            rules = _get(f"repos/{args.repository}/rules/branches/{branch}?per_page=100")
            ruleset_ids.update(rule["ruleset_id"] for rule in rules if "ruleset_id" in rule)
            problems.extend(rule_problems(branch, rules))
            print(f"{branch}: {len(rules)} regla(s) activa(s)")
        hidden = 0
        for ruleset_id in sorted(ruleset_ids):
            ruleset = _get(f"repos/{args.repository}/rulesets/{ruleset_id}")
            if "bypass_actors" not in ruleset:
                hidden += 1
            problems.extend(bypass_problems(ruleset))
    except (OSError, RuntimeError, subprocess.TimeoutExpired, KeyError, TypeError, ValueError) as exc:
        print(f"::error title=final-security::No se pudieron leer los rulesets: {exc}")
        return 1
    if hidden:
        print(
            f"::notice title=final-security::{hidden} ruleset(s) no muestran bypass_actors "
            "a este token (requiere permiso de administración); ci/apply-rulesets.sh "
            "los aplica sin bypass."
        )
    for problem in problems:
        print(f"::error title=final-security::{problem}")
    if problems:
        return 1
    print("dev, test y main están protegidas según el contrato 5.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
