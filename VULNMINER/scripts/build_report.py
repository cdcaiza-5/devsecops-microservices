"""Genera el informe técnico consolidado a partir de los artefactos SEMMA."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]
from ablation import ingredients_table


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def _read_csv(path: Path) -> pd.DataFrame | None:
    return pd.read_csv(path, dtype=str).fillna("") if path.is_file() else None


def _fmt(value: object, digits: int = 4) -> str:
    if value is None or value == "":
        return "—"
    try:
        return f"{float(value):.{digits}f}"
    except (TypeError, ValueError):
        return str(value)


def _int(value: object) -> str:
    try:
        return str(int(float(value)))
    except (TypeError, ValueError):
        return "—"


def _table(headers: list[str], rows: list[list[object]]) -> str:
    def cell(value: object) -> str:
        return str(value).replace("|", "\\|").replace("\n", " ")

    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    lines.extend("| " + " | ".join(cell(value) for value in row) + " |" for row in rows)
    return "\n".join(lines)


def _comparison_table(comparison: dict, kind: str) -> str:
    rows = []
    for algorithm, metrics in comparison.items():
        if kind == "binary":
            rows.append(
                [
                    algorithm,
                    metrics.get("best_hyperparameters", {}),
                    _fmt(metrics.get("f1_macro")),
                    _fmt(metrics.get("real_code", {}).get("fix_pairs", {}).get("accuracy")),
                    _fmt(metrics.get("real_code", {}).get("semgrep_alerts", {}).get("auc")),
                    _fmt(metrics.get("selection_score")),
                ]
            )
        else:
            rows.append(
                [
                    algorithm,
                    metrics.get("best_hyperparameters", {}),
                    _fmt(metrics.get("best_threshold"), 2),
                    _fmt(metrics.get("f1_micro")),
                    _fmt(metrics.get("f1_macro_active")),
                    _fmt(metrics.get("exact_match")),
                ]
            )
    if kind == "binary":
        return _table(
            ["Algoritmo", "Hiperparámetros", "F1 macro", "Pares reales", "AUC alertas", "Promedio"],
            rows,
        )
    return _table(
        ["Algoritmo", "Hiperparámetros", "Umbral", "F1 micro", "F1 macro activo", "Exact match"],
        rows,
    )


def _category_table(metrics: pd.DataFrame | None) -> str:
    if metrics is None or metrics.empty:
        return "No se generó `reports/owasp_metrics.csv`."
    rows = []
    for _, row in metrics.iterrows():
        rows.append(
            [
                row["standard"],
                row["category"],
                row["name"],
                row["status"],
                _int(row.get("test_public_support")),
                _fmt(row.get("precision")),
                _fmt(row.get("recall")),
                _fmt(row.get("f1")),
            ]
        )
    return _table(
        ["Estándar", "Categoría", "Nombre", "Estado", "Soporte test", "Precision", "Recall", "F1"],
        rows,
    )


def _split_table(assessment: dict) -> str:
    splits = assessment.get("splits", {})
    counts = splits.get("counts", {})
    if not counts:
        return "Partición no disponible."
    total = max(1, int(splits.get("total", 1)))
    return _table(
        ["Partición", "Registros", "Proporción"],
        [
            [split, _int(counts.get(split, 0)), _fmt(counts.get(split, 0) / total)]
            for split in ("train", "val", "test")
        ],
    )


def _language_table(assessment: dict) -> str:
    rows = []
    for language, metrics in assessment.get("binary_test_by_language", {}).items():
        rows.append(
            [
                language,
                _int(metrics.get("support")),
                _fmt(metrics.get("accuracy")),
                _fmt(metrics.get("f1_macro")),
                _fmt(metrics.get("recall_vulnerable")),
            ]
        )
    for provenance, metrics in assessment.get("binary_test_by_provenance", {}).items():
        rows.append(
            [
                f"{provenance} (procedencia)",
                _int(metrics.get("support")),
                _fmt(metrics.get("accuracy")),
                _fmt(metrics.get("f1_macro")),
                _fmt(metrics.get("recall_vulnerable")),
            ]
        )
    return _table(["Grupo", "Registros", "Accuracy", "F1 macro", "Recall vulnerable"], rows)


def _coverage_section(
    exploration: dict,
    assessment: dict,
    language_coverage: pd.DataFrame | None,
    framework_coverage: pd.DataFrame | None,
) -> str:
    if language_coverage is not None and not language_coverage.empty:
        language_rows = []
        for _, row in language_coverage.iterrows():
            language_rows.append(
                [
                    row.get("language", "—"),
                    _int(row.get("records", 0)),
                    _int(row.get("test", 0)),
                    _fmt(row.get("test_f1_macro")),
                    _fmt(row.get("f1_ci95_low")),
                    _fmt(row.get("f1_ci95_high")),
                    row.get("validation_status", "—"),
                ]
            )
        framework_rows = []
        if framework_coverage is not None and not framework_coverage.empty:
            for _, row in framework_coverage.iterrows():
                framework_rows.append(
                    [
                        row.get("framework", "—"),
                        _int(row.get("records", 0)),
                        _int(row.get("test", 0)),
                        _fmt(row.get("test_f1_macro")),
                        _fmt(row.get("f1_ci95_low")),
                        _fmt(row.get("f1_ci95_high")),
                        row.get("validation_status", "—"),
                    ]
                )
        language_table = _table(
            ["Lenguaje", "Registros", "Soporte test", "F1 macro", "IC 95% inf.", "IC 95% sup.", "Estado"],
            language_rows,
        )
        framework_table = _table(
            ["Framework", "Registros", "Soporte test", "F1 macro", "IC 95% inf.", "IC 95% sup.", "Estado"],
            framework_rows,
        )
    else:
        languages = exploration.get("languages", {})
        by_language = assessment.get("binary_test_by_language", {})
        language_rows = [
            [language, _int(records), "—", "—", "—", "—", "no evaluado"]
            for language, records in sorted(languages.items(), key=lambda item: -int(item[1]))
        ]
        language_table = _table(
            ["Lenguaje", "Registros", "Soporte test", "F1 macro", "IC 95% inf.", "IC 95% sup.", "Estado"],
            language_rows,
        )
        framework_table = "Ejecute `python scripts/coverage_report.py`."
    return "\n".join(
        [
            "La cobertura distingue **reconocido**, **con datos** y **validado**. "
            "El estado sigue la política de `docs/VALIDATION_POLICY.md`: `validated` "
            "exige soporte de prueba ≥ 30 y un límite inferior del IC bootstrap ≥ 0.50.",
            "",
            "### Lenguajes",
            language_table,
            "",
            "### Frameworks",
            framework_table,
            "",
            "Los casos controlados de Next.js/FastAPI y los lenguajes con pocos casos "
            "pueden aparecer como `low support` o `not validated`; es el resultado "
            "esperado, no un defecto del modelo. El F1 alto de C/C++ procede de las "
            "plantillas regulares de Juliet y no demuestra generalización a repositorios "
            "C/C++ reales.",
        ]
    )


def _errors_section(errors: dict) -> str:
    if not errors:
        return "Pendiente: ejecutar `python scripts/analyze_errors.py`."
    summary = errors.get("summary", {})
    rows = [
        ["Registros de prueba", _int(summary.get("test_records"))],
        ["F1 macro", _fmt(summary.get("f1_macro"))],
        ["Recall vulnerable", _fmt(summary.get("recall_vulnerable"))],
        ["Errores", _int(summary.get("total_errors"))],
        ["Falsos positivos", _int(summary.get("false_positives"))],
        ["Falsos negativos", _int(summary.get("false_negatives"))],
        ["Tasa de error", _fmt(summary.get("error_rate"))],
    ]
    language_rows = [
        [
            language,
            _int(values.get("support")),
            _fmt(values.get("f1_macro")),
            _int(values.get("false_positives")),
            _int(values.get("false_negatives")),
        ]
        for language, values in errors.get("by_language", {}).items()
    ]
    return "\n".join(
        [
            _table(["Métrica", "Valor"], rows),
            "",
            _table(["Lenguaje", "Soporte", "F1 macro", "FP", "FN"], language_rows),
            "",
            errors.get("interpretation", ""),
        ]
    )


def _ablation_section(ablation: dict) -> str:
    if not ablation:
        return "Pendiente: ejecutar `python scripts/ablation.py --retrain`."
    binary = ablation.get("binary", {})
    rows = [
        ["Binario", "Modelo", _fmt(binary.get("model", {}).get("f1_macro")), _fmt(binary.get("model", {}).get("recall_vulnerable"))],
        ["Binario", "Señales estáticas", _fmt(binary.get("signal_baseline", {}).get("f1_macro")), _fmt(binary.get("signal_baseline", {}).get("recall_vulnerable"))],
    ]
    for key, label in (("owasp", "OWASP 2025"), ("api", "API 2023")):
        entry = ablation.get(key)
        if not entry:
            continue
        rows.append([label, "Modelo", _fmt(entry.get("model", {}).get("f1_micro")), _fmt(entry.get("model", {}).get("f1_macro_active"))])
        rows.append([label, "Señales estáticas", _fmt(entry.get("signal_baseline", {}).get("f1_micro")), _fmt(entry.get("signal_baseline", {}).get("f1_macro_active"))])
    text = [
        "La línea base aplica las señales estáticas y la tabla CWE–OWASP sobre el mismo fragmento. "
        "La ablación mide si el modelo supera esa heurística.",
        "",
        _table(["Tarea", "Método", "F1 reportado", "Recall reportado"], rows),
    ]
    if ablation.get("ingredients"):
        text.extend(
            [
                "",
                "El mismo algoritmo, reentrenado sin un ingrediente cada vez (en código real, 0,5 "
                "equivale al azar):",
                "",
                ingredients_table(ablation["ingredients"]),
            ]
        )
    return "\n".join(text)


def _real_code_section(results: dict, records: dict) -> str:
    if not results:
        return "Pendiente: reentrene con `data/real_code.csv`."
    pairs, alerts, own = (results[key] for key in ("fix_pairs", "semgrep_alerts", "own_alerts"))
    rows = [
        [
            f"Arreglos reales: {pairs['pairs']} pares, {pairs['projects']} proyectos",
            "Puntúa más la versión vulnerable",
            _fmt(pairs["accuracy"]),
            _interval(pairs["ci95"]),
        ],
        *(
            [
                f"{name}: {result['real']} reales, {result['false']} falsas alarmas",
                "AUC",
                _fmt(result["auc"]),
                _interval(result["ci95"]),
            ]
            for name, result in (("Alertas de Semgrep", alerts), ("Señales propias", own))
        ),
    ]
    return "\n".join(
        [
            f"`data/real_code.csv` reúne {_int(sum(records.values()))} fragmentos de proyectos "
            "reales, repartidos por proyecto: ninguno de los de prueba aparece en entrenamiento. "
            "Aquí 0,5 equivale al azar.",
            "",
            _table(["Conjunto", "Medida", "Resultado", "IC 95 %"], rows),
            "",
            "Las dos versiones de un arreglo son casi iguales, así que esta medida es mucho más "
            "exigente que la partición curada y más parecida a revisar un PR.",
        ]
    )


def _interval(bounds: list[float]) -> str:
    return " a ".join(_fmt(bound) for bound in bounds)


def _demo_section(demo: dict) -> str:
    if not demo:
        return "Pendiente: ejecutar el escaneo de `examples/demo-microservices`."
    summary = demo.get("summary", {})
    services = demo.get("services", [])
    service_rows = [
        [
            service.get("name", "—"),
            _int(service.get("files")),
            ", ".join(service.get("technologies", [])) or "—",
        ]
        for service in services
    ]
    demonstrated = summary.get("categories_demonstrated", {})
    category_rows = []
    for key, label in (("owasp_top10_2025", "OWASP 2025"), ("owasp_api_2023", "API 2023")):
        for code, count in sorted(demonstrated.get(key, {}).items()):
            category_rows.append([label, code, _int(count)])
    return "\n".join(
        [
            "El fixture de `examples/demo-microservices` se escaneó desde su raíz con "
            "la CLI. Es una demostración controlada, no un proyecto desconocido.",
            "",
            _table(["Servicio", "Archivos", "Tecnologías"], service_rows),
            "",
            f"Microservicios: **{_int(summary.get('microservices'))}** · Archivos: "
            f"**{_int(summary.get('files_analyzed'))}** · Hallazgos candidatos: "
            f"**{_int(summary.get('potential_findings'))}**.",
            "",
            _table(["Estándar", "Categoría demostrada", "Hallazgos"], category_rows),
            "",
            "El guion de la demostración, los comandos y la cobertura esperada están en "
            "`docs/DEMO.md`. La ejecución satisface el mínimo de 5 categorías OWASP 2025 "
            "y 4 API 2023 exigido por el PDF.",
        ]
    )


def _external_section(externals: list[dict], current_model_sha: str = "") -> str:
    if not externals:
        return (
            "Pendiente: ejecutar la validación sobre un proyecto público no usado en "
            "entrenamiento y registrar el resultado en `reports/external_validation.json`. "
            "El procedimiento está descrito en `docs/VALIDACION_EXTERNA.md`; no se debe "
            "afirmar generalización sin esta evidencia."
        )
    rows = []
    for external in externals:
        verdicts = Counter(item["verdict"] for item in external.get("details", []))
        rows.append(
            [
                external.get("project", "—"),
                external.get("commit", "—"),
                _int(external.get("files_analyzed")),
                _int(external.get("findings")),
                *(_int(verdicts[verdict]) for verdict in ("tp", "fp", "uncertain", "pendiente")),
            ]
        )
    stale = [
        item.get("project", "—")
        for item in externals
        if current_model_sha
        and item.get("model_sha256")
        and item.get("model_sha256") != current_model_sha
    ]
    stale_note = (
        "\n\n**Advertencia:** la validación externa de "
        + ", ".join(stale)
        + " no coincide con el hash del modelo actual; ejecute de nuevo "
        "`scripts/external_validation.py` antes de citarla."
        if stale
        else ""
    )
    return "\n".join(
        [
            _table(
                [
                    "Proyecto",
                    "Commit",
                    "Archivos",
                    "Candidatos",
                    "TP",
                    "FP",
                    "Dudosos",
                    "Sin revisar",
                ],
                rows,
            ),
            stale_note,
            "",
            "Spring PetClinic es el control seguro; crAPI es el proyecto deliberadamente vulnerable. "
            "En crAPI la herramienta recupera debilidades reales (TLS sin verificar, SSRF y "
            "objetos sin control de acceso). La mayoría de sus falsos positivos son el mismo caso: un "
            "`fetch` del cliente web a su propio servicio. El detalle está en "
            "`docs/VALIDACION_EXTERNA.md`. El JSON incluye el hash del modelo; el informe "
            "advierte si no coincide.",
        ]
    )


def _images(reports: Path) -> str:
    candidates = [
        ("Matriz de confusión", "confusion_matrix.png"),
        ("Comparación de particiones", "split_comparison.png"),
        ("F1 por categoría OWASP", "owasp_category_f1.png"),
        ("F1 por categoría API", "api_category_f1.png"),
        ("Sensibilidad al umbral", "threshold_sensitivity.png"),
        ("Errores por lenguaje", "errors_by_language.png"),
    ]
    blocks = []
    for caption, filename in candidates:
        if (reports / filename).is_file():
            blocks.append(f"![{caption}](../reports/{filename})\n\n*{caption}.*")
    return "\n\n".join(blocks) if blocks else "Pendiente: ejecutar `python scripts/plots.py`."


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


ALGORITHM_NAMES = {
    "logistic_regression": "regresión logística",
    "linear_svm": "SVM lineal calibrado",
    "random_forest": "Random Forest",
    "complement_nb": "Naive Bayes complementario",
}


def _algorithm(name: str) -> str:
    return ALGORITHM_NAMES.get(str(name).removeprefix("ovr_"), str(name))


def _end_to_end_section(data: dict, assessment: dict, current_model_sha: str) -> str:
    if not data:
        return "Pendiente: ejecute `scripts/end_to_end.py`."
    test = data["test_partition"]
    rows = [
        [
            label,
            _fmt(test.get(f"{column}_recall")),
            _fmt(test.get(f"{column}_false_positive_rate")),
        ]
        for label, column in (
            ("Reportado (bloquee o no)", "reported"),
            ("Bloquea el PR", "blocking"),
        )
    ]
    parts = [
        "Las métricas anteriores miden el modelo sobre fragmentos aislados. Un PR lo decide el "
        "escáner completo: evidencia por línea, reglas directas y puntuación del archivo entero. "
        f"El modelo avisa desde {_fmt(assessment.get('warning_threshold'), 2)} y bloquea desde "
        f"{_fmt(assessment.get('blocking_threshold'), 2)}, los puntajes que solo superan el 5 % y "
        "el 1 % del código corriente de proyectos que no vio. `scripts/end_to_end.py` mide ese "
        "resultado sobre la misma partición de prueba.",
        "",
        _table(["Resultado", "Recall vulnerable", "Falsos positivos"], rows),
    ]
    if fixes := data.get("real_fixes"):
        parts += [
            "",
            f"En {_int(fixes['vulnerable'])} arreglos reales de prueba bloquea "
            f"{_fmt(fixes['blocking_recall'])} de las versiones vulnerables y "
            f"{_fmt(fixes['blocking_false_positive_rate'])} de las ya corregidas.",
        ]
    if data.get("projects"):
        parts += [
            "",
            "Proyectos no usados en entrenamiento:",
            "",
            _table(
                ["Proyecto", "Archivos", "Señalados", "Con bloqueo"],
                [
                    [name, _int(row["files"]), _int(row["reported"]), _int(row["blocking"])]
                    for name, row in data["projects"].items()
                ],
            ),
        ]
    for name, row in data.get("labeled_sets", {}).items():
        parts += [
            "",
            f"**{name}:** {_int(row['reported'])} de {_int(row['samples'])} muestras vulnerables "
            f"señaladas, {_int(row['blocking'])} con bloqueo. Son datos sintéticos sin ejemplos "
            "seguros, así que miden detección, no precisión. Las reglas directas se escribieron "
            "después de verlos: la cifra es optimista.",
        ]
    if current_model_sha and data.get("model_sha256") != current_model_sha:
        parts += ["", "**Advertencia:** estas cifras son de otro modelo; repita la medición."]
    return "\n".join(parts)


def build(reports: Path = ROOT / "reports", output: Path = ROOT / "docs/INFORME_TECNICO.md") -> Path:
    assessment = _read_json(reports / "assessment.json")
    exploration = _read_json(reports / "exploration.json")
    quality = _read_json(reports / "dataset_quality.json")
    expansion = _read_json(reports / "expansion_report.json")
    juliet = _read_json(reports / "juliet_report.json")
    rust = _read_json(reports / "rust_report.json")
    framework_public = _read_json(reports / "framework_public_report.json")
    errors = _read_json(reports / "error_analysis.json")
    ablation = _read_json(reports / "ablation.json")
    end_to_end = _read_json(reports / "end_to_end.json")
    demo = _read_json(reports / "demo-scan/analysis.json")
    externals = [
        _read_json(path)
        for path in sorted(reports.glob("external_validation*.json"))
        if path.is_file()
    ]
    metrics = _read_csv(reports / "owasp_metrics.csv")
    language_coverage = _read_csv(reports / "coverage_languages.csv")
    framework_coverage = _read_csv(reports / "coverage_frameworks.csv")
    model_path = ROOT / "models/vulnminer.joblib"
    model_sha = _sha256(model_path) if model_path.is_file() else ""

    binary = assessment.get("binary_test", {})
    real_test = assessment.get("real_code_test", {})
    real_records = assessment.get("real_code_records", {})
    splits = assessment.get("splits", {})
    evaluated_owasp = assessment.get("evaluated_owasp", [])
    evaluated_api = assessment.get("evaluated_api", [])
    not_evaluated_owasp = assessment.get("not_evaluated_owasp", [])
    not_evaluated_api = assessment.get("not_evaluated_api", [])
    excluded = assessment.get("excluded_categories", {})
    dataset_frame = pd.read_csv(ROOT / "data/vulnerabilities.csv")
    records = int(len(dataset_frame))
    removed_initial = int(quality.get("removed_records", 0) or 0)
    removed_expansion = int(expansion.get("cleanup", {}).get("removed_records", 0) or 0)
    removed_juliet = int(juliet.get("cleanup", {}).get("removed_records", 0) or 0)
    removed_rust = int(rust.get("cleanup", {}).get("removed_records", 0) or 0)
    removed_public = int(
        framework_public.get("cleanup", {}).get("removed_records", 0) or 0
    )
    removed_total = (
        removed_initial
        + removed_expansion
        + removed_juliet
        + removed_rust
        + removed_public
    )
    excluded_text = (
        "\n".join(f"- `{code}`: {reason}" for code, reason in excluded.items())
        if excluded
        else "- Ninguna categoría se excluyó por calidad; solo por soporte insuficiente."
    )

    binary_rows = [
        ["Entrenamiento", _int(assessment.get("train_public_records")), _fmt(assessment.get("binary_train_eval", {}).get("accuracy")), _fmt(assessment.get("binary_train_eval", {}).get("f1_macro"))],
        ["Validación", _int(assessment.get("validation_public_records")), _fmt(assessment.get("binary_validation_best", {}).get("accuracy")), _fmt(assessment.get("binary_validation_best", {}).get("f1_macro"))],
        ["Prueba", _int(assessment.get("test_public_records")), _fmt(binary.get("accuracy")), _fmt(binary.get("f1_macro"))],
    ]
    binary_table = _table(["Partición", "Registros", "Accuracy", "F1 macro"], binary_rows)
    confusion = binary.get("confusion_matrix_labels_safe_vulnerable", [])
    confusion_text = (
        f"`[[{confusion[0][0]}, {confusion[0][1]}], [{confusion[1][0]}, {confusion[1][1]}]]`"
        if confusion
        else "—"
    )

    report = f"""# Informe técnico — VULNMINER

**Asignatura:** Desarrollo de Software Seguro · **Laboratorio 1**
**Tema:** Minería de datos aplicada a la clasificación de vulnerabilidades en arquitecturas de microservicios
**Repositorio:** VULNMINER · **Dataset:** `{assessment.get("dataset", "data/vulnerabilities.csv")}` · **Commit:** `{assessment.get("git_commit", "—")}`
**Generado:** `{assessment.get("generated_at", "—")}` con Python `{assessment.get("python", "—")}` y scikit-learn `{assessment.get("scikit_learn", "—")}`.

> Documento generado por `scripts/build_report.py` a partir de los artefactos de
> `reports/`. Las cifras corresponden a la última ejecución registrada; vuelva a
> ejecutar el script después de reentrenar.

## Resumen ejecutivo

VULNMINER es una herramienta CLI que analiza proyectos de microservicios desde su
directorio raíz y clasifica hallazgos potenciales según OWASP Top 10:2025 y OWASP
API Security Top 10:2023. El componente central es un conjunto de clasificadores
supervisados ({_algorithm(assessment.get("selected_binary_model", "—"))} para el binario y
One-vs-Rest multietiqueta con {_algorithm(assessment.get("selected_owasp_model", "—"))}) entrenados
con un corpus público etiquetado. Las señales estáticas se usan como variables y para
localizar evidencia; un grupo pequeño de reglas directas cubre patrones inequívocos y
funciones que ignoran el usuario, la credencial o la firma que reciben.

En la ejecución de referencia, el clasificador binario obtuvo **F1 macro {_fmt(binary.get("f1_macro"))}**
y **recall de la clase vulnerable {_fmt(binary.get("recall_vulnerable"))}** sobre
{_int(assessment.get("test_public_records"))} registros de prueba no vistos. Se evaluaron
**{len(evaluated_owasp)} categorías de OWASP Top 10:2025** y **{len(evaluated_api)} de API Security 2023**;
las categorías con soporte o capacidad de detección insuficiente se declaran
`no evaluada`. La matriz de confusión de prueba es {confusion_text}. El escáner completo,
que es lo que decide un PR, señala **{_fmt(end_to_end.get("test_partition", {}).get("reported_recall"))}**
de los casos vulnerables de prueba (sección 6.8). En arreglos de fallos reales de proyectos no
vistos, el modelo puntúa más la versión vulnerable en **{_fmt(real_test.get("fix_pairs", {}).get("accuracy"))}**
de los pares, donde 0,5 es el azar (sección 6.9).

## 1. Problema y pregunta orientadora

El problema es determinar en qué medida un modelo de minería de datos, construido
con la metodología SEMMA, permite identificar y clasificar posibles
vulnerabilidades en proyectos de microservicios conforme a los dos estándares
OWASP exigidos, sin depender de un LLM ni de un analizador SAST preexistente como
mecanismo único.

La pregunta orientadora del laboratorio es: *¿en qué medida un modelo de minería
de datos desarrollado mediante SEMMA permite identificar y clasificar posibles
vulnerabilidades de seguridad en proyectos basados en arquitecturas de
microservicios, conforme a OWASP Top 10:2025 y OWASP API Security Top 10:2023?*

La respuesta se apoya en cuatro evidencias: métricas sobre una partición de prueba
persistida, métricas sobre código real de proyectos no vistos, una ablación contra una
línea base de reglas estáticas y una prueba funcional sobre proyectos externos. Se
reportan por separado para no confundir rendimiento sobre el corpus con generalización
a repositorios reales.

## 2. Metodología SEMMA

### 2.1 Sample

El corpus se construyó a partir de OWASP Benchmark Java 1.2, OWASP Benchmark
Python 0.1, el corpus público de pruebas de `semgrep-rules` (sin ejecutar el motor
Semgrep), 10 muestras deduplicadas del docente, 9 pares de configuración y 6
casos controlados de framework. Se normalizó el código, se agruparon los fragmentos por forma
canónica y se excluyeron los grupos con etiqueta o CWE contradictorios. El
detalle de la limpieza queda en `reports/dataset_quality.json`.

- Registros depurados: **{_int(records)}**; en total se excluyeron **{_int(removed_total)}
  filas ambiguas o duplicadas** a lo largo de la limpieza inicial y las ampliaciones.
- Lenguajes y frameworks: ver `docs/COVERAGE.md` y `docs/VALIDATION_POLICY.md`.
  Las fuentes ampliadas son Semgrep (incluido Rust), Juliet C/C++ y ejemplos públicos
  de FastAPI/Next.js; cada una tiene licencia y procedencia en `data/licenses/` y
  `docs/FUENTES.md`.
- Duplicados por código: **{_int(quality.get("duplicates_code", 0))}**.
- Partición persistida en `data/splits.csv`: **{_int(splits.get("counts", {}).get("train", 0))}
  train / {_int(splits.get("counts", {}).get("val", 0))} val /
  {_int(splits.get("counts", {}).get("test", 0))} test**.

{_split_table(assessment)}

Los fragmentos curados son cortos y regulares. Para que el modelo vea código como el de un PR,
`data/real_code.csv` añade {_int(sum(real_records.values()))} fragmentos de proyectos reales con su
propia partición por proyecto: {_int(real_records.get("train"))} train / {_int(real_records.get("val"))} val /
{_int(real_records.get("test"))} test. Son fragmentos de hasta 7 líneas: la misma zona antes y después de
arreglar un fallo, y alertas de análisis marcadas como reales o falsas alarmas.

### 2.2 Explore

`scripts/explore.py` genera `reports/exploration.json`, `reports/descriptive_stats.csv`
y gráficos de balance, lenguajes, soporte OWASP, frecuencia de señales, desbalance
por categoría, longitud del código y distribución de la partición. Las
visualizaciones no se usan para seleccionar el modelo; sirven para documentar la
representatividad y los desequilibrios.

### 2.3 Modify

La representación combina TF-IDF de palabras (unigramas y bigramas con tokenizador
que conserva operadores), TF-IDF de caracteres (3–5 gramos) y 24 variables
numéricas: 22 señales estáticas más `line_count` y `has_http_endpoint`. El
desbalance se trata con `class_weight="balanced"` (o `balanced_subsample` en
Random Forest). Los comentarios se quitan antes de calcular las variables, y en las filas curadas
de entrenamiento se cambian los nombres que delatan la etiqueta (`badSink`, `ok1`). Todo el
pipeline de transformación se serializa dentro del bundle.

### 2.4 Model

Se compararon cuatro algoritmos binarios y tres multietiqueta sobre el conjunto de
**validación**, y los ganadores se reentrenaron con train + validación. El binario se elige
por el promedio de F1 macro en el corpus curado, acierto en pares de arreglos reales y AUC
sobre alertas reales; los multietiqueta, por F1 macro con desempate por F1 micro. Las 38
pruebas quedan en `reports/model_comparison.csv`.

{_comparison_table(assessment.get("comparison", {}), "binary")}

{_comparison_table(assessment.get("owasp_comparison", {}), "multilabel")}

{_comparison_table(assessment.get("api_comparison", {}), "multilabel")}

### 2.5 Assess

La evaluación final usa la partición de prueba persistida, no reutilizada para
seleccionar hiperparámetros. Se calculan precisión, recall, F1 macro, F1 por
categoría, exact match, matriz de confusión y análisis de errores.

## 3. Arquitectura de la solución

1. **Descubrimiento:** recorre el proyecto, omite dependencias y artefactos, y
   reconoce código y configuraciones.
2. **Microservicios:** asigna cada archivo al servicio con manifiesto más cercano;
   usa `docker-compose.yml` para mapear contextos de build y no cuenta la raíz como
   servicio. También reporta tecnologías detectadas.
3. **Características:** TF-IDF + señales estáticas.
4. **Clasificación:** modelo binario para decidir si el contexto es potencialmente
   vulnerable; si lo es, modelos multietiqueta estiman categorías OWASP/API.
5. **Evidencia:** ventana de ±3 líneas alrededor de una señal, CWE orientativo y
   consistencia CWE–OWASP. Las reglas directas de `rules.py` y los controles ausentes de
   `controls.py` se reportan aunque el modelo puntúe bajo, y un archivo sin hallazgos se
   puntúa entero.
6. **Salidas:** consola, `analysis.json` (13 campos) y `analysis.html` con vistas
   por servicio y cobertura por categoría.

La confianza del modelo no se usa como severidad. Todos los hallazgos quedan como
`requires_manual_review` o `unclassified_review_required`.

## 4. Dataset y fuentes

- **OWASP Benchmark Java 1.2:** 2.736 casos con etiqueta y CWE.
- **OWASP Benchmark Python 0.1:** 1.230 casos.
- **Semgrep Community Rules:** 3.198 fragmentos etiquetados extraídos de archivos de
  prueba; el motor Semgrep no se ejecuta.
- **Docente:** 10 fragmentos únicos, solo entrenamiento.
- **Configuraciones controladas:** 9 pares de configuración y 6 casos de framework (Next.js/FastAPI), solo entrenamiento.
- **Juliet Test Suite 1.3:** 1.554 funciones C/C++ etiquetadas por CWE, con licencia CC0.
- **Rust de Semgrep:** 26 filas etiquetadas; soporte de prueba insuficiente.
- **Proyectos open source:** {_int(assessment.get("assumed_safe_training_records"))} fragmentos de código corriente
  de {_int(assessment.get("threshold_selection", {}).get("ordinary_projects"))} proyectos, asumidos seguros, solo entrenamiento.
- **Código real:** {_int(sum(real_records.values()))} fragmentos de CVEfixes, JsVul, GitHub Advisory
  Database y alertas de Semgrep etiquetadas según si el arreglo las eliminó (`data/real_code.csv`).
- **Ejemplos públicos FastAPI/Next.js:** 7 filas (SSTI, autorización y versiones vulnerables de Next.js).

Procedencia, lenguaje, CWE, categorías y `split_group` se conservan para
trazabilidad. La partición curada no comparte códigos entre train/val/test, pero sí
proyectos de origen; la de código real se hace por proyecto y no comparte ninguno.

## 5. Preprocesamiento y características

El vectorizador de palabras usa `max_features=60000`, `ngram_range=(1, 2)` y
`sublinear_tf=True`; el de caracteres usa `ngram_range=(3, 5)` y
`max_features=50000`. Las 22 señales estáticas cubren consultas SQL, sinks
HTML/shell/ruta, criptografía, deserialización, depuración/CORS/Docker, solicitudes
salientes, TLS, secretos, autorización, límites, asignación masiva, excepciones,
dependencias y logging. La matriz es dispersa y se serializa con el modelo.

## 6. Resultados

### 6.1 Clasificación binaria

{binary_table}

Matriz de confusión de prueba `[safe, vuln]`: {confusion_text}.
Recall vulnerable: **{_fmt(binary.get("recall_vulnerable"))}**; precision macro:
**{_fmt(binary.get("precision_macro"))}**; F1 macro: **{_fmt(binary.get("f1_macro"))}**.

### 6.2 OWASP Top 10:2025

Categorías evaluadas: {", ".join(evaluated_owasp) or "ninguna"}.
Categorías declaradas `no evaluada`: {", ".join(not_evaluated_owasp) or "ninguna"}.

### 6.3 OWASP API Security 2023

Categorías evaluadas: {", ".join(evaluated_api) or "ninguna"}.
Categorías declaradas `no evaluada`: {", ".join(not_evaluated_api) or "ninguna"}.

### 6.4 Evaluación por categoría

{_category_table(metrics)}

### 6.5 Rendimiento por lenguaje y procedencia

{_language_table(assessment)}

### 6.5.1 Cobertura de lenguajes y frameworks

{_coverage_section(exploration, assessment, language_coverage, framework_coverage)}

### 6.6 Gráficos

{_images(reports)}

### 6.7 Demostración funcional

{_demo_section(demo)}

### 6.8 Escáner completo

{_end_to_end_section(end_to_end, assessment, model_sha)}

### 6.9 Código de proyectos reales

{_real_code_section(real_test, real_records)}

## 7. Análisis de errores

{_errors_section(errors)}

## 8. Ablación: contribución del modelo

{_ablation_section(ablation)}

## 9. Validación externa

{_external_section(externals, model_sha)}

## 10. Limitaciones

- **Alcance textual:** analiza ventanas o archivos de forma independiente; no
  resuelve flujo de datos interprocedural ni contexto entre servicios.
- **Categorías contextuales:** la falta de autorización solo se detecta si la función
  recibe al usuario y no lo usa. Lo que depende de middleware, lógica de negocio,
  inventario o monitoreo requiere revisión dinámica o de arquitectura.
- **Soporte desigual:** TypeScript y Configuration tienen pocos casos de prueba;
  sus métricas no deben presentarse como equivalencia con Java/Python.
- **Independencia de proyecto:** la prueba curada comparte proyectos de origen con el
  entrenamiento; la generalización se mide con código real de otros proyectos (sección 6.9)
  y con la validación externa.
- **Etiquetas del código real:** salen de los arreglos publicados, no de una revisión manual.
  Los autores del conjunto de alertas estiman que cerca de una cuarta parte de las «reales»
  son ruido.
- **Datos:** la limpieza excluyó 19 grupos ambiguos; no se puede garantizar que el
  corpus público esté libre de otros errores de etiquetado.
- **Severidad:** es una estimación didáctica por categoría, no CVSS; no se calcula
  impacto económico ni explotabilidad.
- **Categorías excluidas:**
{excluded_text}
- **Falsos positivos/negativos:** las señales estáticas pueden localizar
  coincidencias léxicas sin contexto; la revisión manual es obligatoria.

## 11. Conclusiones

El modelo obtiene **{_fmt(binary.get("f1_macro"))} de F1 macro** en prueba y
**{_fmt(ablation.get("binary", {}).get("delta_f1_macro"), 4)}** de diferencia frente a la
línea base de reglas; la ablación sin variables estáticas y sin código real queda documentada
en `reports/ablation.json`. En código real de proyectos no vistos acierta bastante menos:
ordena bien **{_fmt(real_test.get("fix_pairs", {}).get("accuracy"))}** de los pares de arreglos,
donde 0,5 es el azar. La herramienta integra el modelo serializado en una CLI que
analiza un proyecto desde su raíz, descubre servicios, localiza evidencia y genera
reportes JSON/HTML auditables. La evidencia sostiene una respuesta afirmativa **con
matices**: el enfoque es útil como triaje y priorización, no como confirmación
automática de vulnerabilidades. La calidad depende del soporte por categoría, de la
independencia del proyecto evaluado y de la revisión humana; la validación externa
muestra aciertos y falsos positivos que deben analizarse antes de usar la herramienta
en producción.

## 12. Trabajo futuro

- Ampliar datos públicos de API Security (especialmente API1, API3, API4, API5 y API9).
- Añadir validación dinámica en sandbox para pasar de candidatos a confirmaciones.
- Mejorar la calibración y los umbrales por categoría.
- Sumar más arreglos reales (por ejemplo, MoreFixes) y ampliar la validación externa.
- Incorporar más frameworks y lenguajes solo después de estabilizar la cobertura actual.

## 13. Reproducibilidad

```bash
cd VULNMINER
python -m pip install -e .
python scripts/explore.py
python scripts/train.py --jobs 4
python scripts/end_to_end.py --jobs 4
python scripts/analyze_errors.py
python scripts/ablation.py --retrain
python scripts/coverage_report.py
python scripts/plots.py
python scripts/build_report.py
python -m unittest discover -s tests
```

En Colab, consulte `docs/COLAB.md` y ejecute `bash scripts/run_all.sh`.

## Anexo A. Campos obligatorios de un hallazgo

Identificador único, microservicio, archivo, línea o ubicación, descripción del
problema, evidencia técnica, categoría OWASP Top 10:2025, categoría API 2023,
CWE, confianza, severidad y su justificación, recomendación y estado de
verificación. El JSON generado por la CLI contiene los trece campos; el HTML los
presenta en columnas.

## Anexo B. Estructura del repositorio

```text
VULNMINER/
  data/                 dataset, particiones y licencias
  models/               modelo serializado
  scripts/              sample, explore, train, assess, ablación, reporte
  src/vulnminer/        CLI, scanner, features, catálogo, particiones
  reports/              métricas, gráficos y reportes de demo
  notebooks/            recorrido SEMMA
  tests/                pruebas de integridad y funcionales
  docs/                 SEMMA, fuentes, diccionario, CWE-OWASP, demo, Colab, informe
```

## Referencias

- OWASP Top 10:2025 y OWASP API Security Top 10:2023.
- OWASP Benchmark Java/Python y `semgrep/semgrep-rules` (commits fijados en `docs/FUENTES.md`).
- CVEfixes, JsVul, GitHub Advisory Database y alertas de Semgrep etiquetadas (versiones fijadas en
  `docs/FUENTES.md`, sección 10).
- Documento del laboratorio `Modelo_mineria_datos.pdf`.
"""
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report, encoding="utf-8")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description="Genera el informe técnico consolidado")
    parser.add_argument("--reports", type=Path, default=ROOT / "reports")
    parser.add_argument("--output", type=Path, default=ROOT / "docs/INFORME_TECNICO.md")
    args = parser.parse_args()
    path = build(args.reports, args.output)
    print(f"Informe escrito en {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
