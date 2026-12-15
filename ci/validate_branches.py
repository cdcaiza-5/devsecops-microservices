#!/usr/bin/env python3
"""Valida la rama de origen y la de destino de un PR (sección 4.2 del enunciado).

Solo se permiten feature/* → dev, dev → test y test → main, y únicamente con
ramas de este repositorio: un fork podría llamar `dev` o `test` a cualquier rama.

    python3 ci/validate_branches.py feature/login dev
"""
from __future__ import annotations

import argparse
import sys

# Rama destino → rama de origen permitida.
FLOW = {"dev": "feature/*", "test": "dev", "main": "test"}


def rejection(source: str, target: str, same_repository: bool = True) -> str | None:
    """None si la integración está permitida; si no, el motivo del rechazo."""
    if not same_repository:
        return "el PR viene de un fork: solo se integran ramas de este repositorio"
    allowed = FLOW.get(target)
    if allowed is None:
        return f"{target} no es una rama de integración (dev, test o main)"
    if allowed == "feature/*":
        valid = source.startswith("feature/") and len(source) > len("feature/")
    else:
        valid = source == allowed
    if not valid:
        return f"{source} → {target} no está permitido: {target} solo recibe PR desde {allowed}"
    return None


def _escape(value: str) -> str:
    """Escapa un valor para un comando de flujo de GitHub Actions (::error::)."""
    return value.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def main(argv: list[str] | None = None) -> int:
    cli = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    cli.add_argument("source", help="rama de origen del PR (github.head_ref)")
    cli.add_argument("target", help="rama de destino del PR (github.base_ref)")
    cli.add_argument("--head-repo", default="", help="repositorio de la rama de origen")
    cli.add_argument("--base-repo", default="", help="repositorio de la rama de destino")
    args = cli.parse_args(argv)
    same_repository = not args.head_repo or args.head_repo == args.base_repo
    reason = rejection(args.source, args.target, same_repository)
    if reason:
        print(f"::error title=branch-policy::{_escape(reason)}")
        print("Flujo permitido: feature/* → dev, dev → test, test → main.")
        return 1
    print(f"{args.source} → {args.target}: integración permitida.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
