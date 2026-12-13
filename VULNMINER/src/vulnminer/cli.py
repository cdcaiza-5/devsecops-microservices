"""Interfaz de línea de comandos VULNMINER.

Códigos de salida (tabla 1): 0 sin hallazgos bloqueantes, 1 con hallazgos
bloqueantes y 2 si el análisis no se completa.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from . import __version__
from .policy import (
    DEFAULT_FAIL_ON,
    EXIT_ERROR,
    FAIL_ON_CHOICES,
    apply_policy,
    error_report,
)
from .scanner import scan, write_reports

STANDARDS = {"owasp2025", "api2023"}
FORMATS = {"json", "html", "markdown"}


def _model_candidates() -> list[Path]:
    package_data = Path(__file__).resolve().parent / "data" / "vulnminer.joblib"
    return [
        package_data,
        Path(__file__).resolve().parents[2] / "models" / "vulnminer.joblib",
        Path.cwd() / "models" / "vulnminer.joblib",
    ]


def default_model_path() -> Path:
    """VULNMINER_MODEL si está definida (sin respaldo); si no, el primer modelo encontrado."""
    configured = os.environ.get("VULNMINER_MODEL")
    if configured:
        return Path(configured).expanduser()
    candidates = _model_candidates()
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return candidates[1]


def changed_files(base_ref: str, project_root: Path | None = None) -> list[str]:
    """Archivos modificados entre base_ref y HEAD, relativos a project_root."""
    root = (project_root or Path.cwd()).resolve()
    cwd = root.parent if root.is_file() else root
    try:
        result = subprocess.run(
            [
                "git",
                "-c",
                "core.quotepath=false",
                "diff",
                "--relative",
                "--name-only",
                "--diff-filter=ACMRT",
                f"{base_ref}...HEAD",
            ],
            cwd=cwd,
            capture_output=True,
            text=True,
            check=True,
            timeout=60,
        )
    except subprocess.CalledProcessError as exc:
        detail = ((exc.stderr or "").strip() or str(exc)).splitlines()[0]
        raise RuntimeError(
            f"No se pudieron obtener los archivos modificados desde {base_ref}: {detail}"
        ) from exc
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise RuntimeError(
            f"No se pudieron obtener los archivos modificados desde {base_ref}: {exc}"
        ) from exc
    return [
        line.strip()
        for line in result.stdout.splitlines()
        if line.strip()
    ]


def parser() -> argparse.ArgumentParser:
    cli = argparse.ArgumentParser(
        prog="vulnminer",
        description="Clasificador experimental de riesgos de código para microservicios",
        epilog="Códigos de salida: 0 sin hallazgos bloqueantes, 1 con hallazgos "
        "bloqueantes, 2 si el análisis no se completa.",
    )
    cli.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = cli.add_subparsers(dest="command", required=True)
    cmd = commands.add_parser("scan", help="analiza un proyecto o repositorio")
    cmd.add_argument("path", type=Path, help="directorio raíz del proyecto")
    cmd.add_argument(
        "--standards",
        default="owasp2025,api2023",
        help="lista separada por coma: owasp2025,api2023",
    )
    cmd.add_argument(
        "--format",
        default="json,html",
        help="formatos de salida: json,html,markdown (o md)",
    )
    cmd.add_argument(
        "--output",
        type=Path,
        default=Path("./reportes"),
        help="directorio de reportes",
    )
    cmd.add_argument(
        "--model",
        type=Path,
        default=None,
        help="ruta del modelo serializado; por defecto VULNMINER_MODEL o, si no está "
        "definida, el modelo del paquete o models/vulnminer.joblib",
    )
    cmd.add_argument(
        "--files",
        nargs="*",
        default=None,
        help="analiza solo estos archivos (rutas relativas a la raíz del proyecto)",
    )
    cmd.add_argument(
        "--changed-only",
        action="store_true",
        help="analiza solo los archivos modificados respecto de --base-ref",
    )
    cmd.add_argument(
        "--base-ref",
        default="origin/main",
        help="referencia base para --changed-only (por defecto origin/main)",
    )
    cmd.add_argument(
        "--fail-on-severity",
        choices=FAIL_ON_CHOICES,
        default=DEFAULT_FAIL_ON,
        help="severidad mínima que bloquea el PR (código 1); none no bloquea nunca "
        f"(por defecto {DEFAULT_FAIL_ON})",
    )
    run = cmd.add_argument_group("datos de la ejecución que se copian al reporte")
    run.add_argument("--repository", default="", help="repositorio, p. ej. owner/repo")
    run.add_argument("--commit", default="", help="SHA del commit analizado")
    run.add_argument("--run-url", default="", help="URL de la ejecución del pipeline")
    run.add_argument("--author", default="", help="autor del PR")
    run.add_argument("--pr-number", default="", help="número del PR")
    run.add_argument("--pr-title", default="", help="título del PR")
    run.add_argument("--source-branch", default="", help="rama de origen del PR")
    run.add_argument("--target-branch", default="", help="rama de destino del PR")
    return cli


def _format_categories(finding: dict, key: str) -> str:
    return ", ".join(item["code"] for item in finding[key]) or "—"


def _print_findings(report: dict) -> None:
    for index, finding in enumerate(report["findings"], 1):
        location = (
            f"{finding['file']}:{finding['line']}"
            if finding.get("line")
            else finding["file"]
        )
        print("-" * 48)
        print(f"HALLAZGO {index:03d}")
        print("-" * 48)
        print(f"Servicio: {finding['microservice']}")
        print(f"Archivo: {location}")
        print(f"OWASP Top 10: {_format_categories(finding, 'owasp_top10_2025')}")
        print(f"OWASP API: {_format_categories(finding, 'owasp_api_2023')}")
        print(f"CWE: {finding.get('cwe') or '—'}")
        print(f"Problema potencial: {finding['problem']}")
        print(f"Evidencia: {finding['evidence']['description']}")
        if finding["evidence"].get("line_excerpt"):
            print(f"  {finding['evidence']['line_excerpt']}")
        print(f"Confianza del modelo: {finding['confidence']:.2f}")
        print(f"Severidad estimada: {finding['severity_estimate']}")
        print(f"  Justificación: {finding['severity_basis']}")
        print(f"Bloquea el PR: {'sí' if finding['blocking'] else 'no'}")
        print(f"Estado: {finding['status']}")
        for recommendation in finding["recommendations"]:
            print(f"Recomendación: {recommendation}")
    print("=" * 48)


def _print_summary(report: dict, paths: list[Path]) -> None:
    summary = report["summary"]
    demonstrated = summary["categories_demonstrated"]
    result = report["result"]
    print("=" * 48)
    print("VULNMINER - SECURITY SCAN")
    print("=" * 48)
    print(f"Proyecto: {report.get('project_name') or report['project_root']}")
    print(f"Microservicios identificados: {summary['microservices']}")
    print(f"Archivos analizados: {summary['files_analyzed']}")
    print(f"Hallazgos potenciales: {summary['potential_findings']}")
    print(
        "Categorías demostradas: "
        f"OWASP 2025 {len(demonstrated['owasp_top10_2025'])}/10 | "
        f"API 2023 {len(demonstrated['owasp_api_2023'])}/10"
    )
    for service in report.get("services", []):
        technologies = ", ".join(service["technologies"]) or "tecnologías no detectadas"
        print(f"  - {service['name']} ({service['files']} archivos; {technologies})")
    _print_findings(report)
    print("REPORTES GENERADOS")
    print("-" * 48)
    for path in paths:
        print(f"  {path}")
    print("=" * 48)
    print(
        f"RESULTADO: {result['status'].upper()} — {result['blocking_findings']} "
        f"hallazgo(s) bloqueante(s) con la política «{result['policy']}» "
        f"(código {result['exit_code']})"
    )


def _parse_list(value: str) -> set[str]:
    return {item.strip().lower() for item in value.split(",") if item.strip()}


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    standards = _parse_list(args.standards)
    formats = {"markdown" if item == "md" else item for item in _parse_list(args.format)}
    metadata = {
        "repository": args.repository,
        "commit": args.commit,
        "run_url": args.run_url,
    }
    pr_metadata = {
        "number": args.pr_number,
        "author": args.author,
        "title": args.pr_title,
        "source": args.source_branch,
        "target": args.target_branch,
    }
    try:
        unknown = standards - STANDARDS
        if unknown or not standards:
            raise ValueError(
                f"Estándares no válidos: {', '.join(sorted(unknown)) or '(vacío)'}"
            )
        bad_formats = formats - FORMATS
        if bad_formats or not formats:
            raise ValueError(
                f"Formatos no válidos: {', '.join(sorted(bad_formats)) or '(vacío)'}"
            )

        only_files: list[str] | None = None
        if args.files is not None or args.changed_only:
            selected = list(args.files or [])
            if args.changed_only:
                selected.extend(changed_files(args.base_ref, args.path))
            only_files = list(dict.fromkeys(selected))

        report = scan(
            args.path,
            args.model or default_model_path(),
            standards,
            args.output,
            only_files=only_files,
            pr_metadata=pr_metadata,
        )
        report = apply_policy(report, args.fail_on_severity, metadata)
        paths = write_reports(report, args.output, formats)
    except Exception as exc:  # noqa: BLE001 - cualquier fallo debe terminar en código 2
        message = str(exc) or exc.__class__.__name__
        print(f"vulnminer: error: {message}", file=sys.stderr)
        failed = error_report(
            message,
            args.fail_on_severity,
            standards & STANDARDS,
            pr_metadata,
            metadata,
        )
        try:
            written = write_reports(failed, args.output, (formats & FORMATS) or {"json"})
            for path in written:
                print(f"vulnminer: reporte de error: {path}", file=sys.stderr)
        except OSError as write_error:
            print(
                f"vulnminer: error: no se pudo escribir el reporte de error: {write_error}",
                file=sys.stderr,
            )
        return EXIT_ERROR

    _print_summary(report, paths)
    return report["result"]["exit_code"]
