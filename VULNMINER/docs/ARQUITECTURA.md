# Arquitectura

VULNMINER separa el pipeline offline de entrenamiento del pipeline online de
escaneo. El modelo y su preprocesamiento se serializan juntos; la CLI solo carga e
infiere.

```mermaid
flowchart LR
    A[Repositorio del proyecto] --> B[Descubrimiento de archivos y servicios]
    B --> C[Extracción de ventanas y señales]
    C --> D[Modelo binario]
    D -->|vulnerable| E[Modelos OWASP 2025 + API 2023]
    D -->|seguro| F[Sin hallazgo]
    E --> G[Consistencia CWE-OWASP]
    G --> H[Confianza, severidad y estado]
    H --> I[Consola + analysis.json + analysis.html]
```

## Componentes

| Componente | Responsabilidad |
|---|---|
| `data/vulnerabilities.csv` | Corpus etiquetado con procedencia, CWE, categorías y `split_group`. |
| `data/splits.csv` | Manifiesto `record_id → split` de la partición 70/15/15. |
| `scripts/build_dataset.py` | Ingesta y normalización de las fuentes públicas. |
| `scripts/clean_dataset.py` | Deduplicación por código canónico, exclusión de grupos ambiguos y regeneración de la partición. |
| `scripts/explore.py` | Estadísticas, tablas y visualizaciones exploratorias. |
| `scripts/train.py` | Ajuste de hiperparámetros, selección, entrenamiento final, serialización y evaluación. |
| `scripts/analyze_errors.py` | Análisis de FP/FN por lenguaje, procedencia y CWE. |
| `scripts/ablation.py` | Comparación contra señales estáticas y ablación de variables. |
| `scripts/plots.py` | Matriz de confusión, F1 por categoría, particiones y sensibilidad al umbral. |
| `scripts/build_report.py` | Informe técnico consolidado a partir de los artefactos. |
| `src/vulnminer/scanner.py` | Descubrimiento, evidencia, inferencia y reportes. |
| `src/vulnminer/cli.py` | Interfaz `vulnminer scan` y códigos de salida 0/1/2. |
| `src/vulnminer/policy.py` | Política de bloqueo (`--fail-on-severity`), `result` y reporte de error. |
| `src/vulnminer/features.py` | TF-IDF de palabras/caracteres y 24 variables numéricas. |
| `src/vulnminer/catalog.py` | Catálogo OWASP, correspondencias CWE, remediaciones y política de exclusión. |

## Descubrimiento y microservicios

1. `iter_files` recorre el proyecto y omite `.git`, entornos virtuales,
   `node_modules`, artefactos de build, el directorio de salida, las rutas de
   `.vulnminerignore` y archivos de más de 1 MB. En modo PR acepta `--files` o `--changed-only` y analiza únicamente los
   archivos modificados (`git diff --diff-filter=ACMRT`).
2. `resolve_service` busca el manifiesto de servicio más cercano
   (`package.json`, `pom.xml`, `pyproject.toml`, `requirements.txt`, `go.mod`,
   `Gemfile`, `composer.json`, `build.gradle`, `Cargo.toml`, `Package.swift`,
   `build.sbt` o un `*.csproj`).
3. `docker-compose.yml` se parsea para mapear cada contexto de `build` al nombre
   del servicio Compose.
4. Los `pom.xml` con `<modules>` y los `package.json` con `workspaces` se tratan
   como agregadores: no se cuentan como microservicios.
5. Los archivos de la raíz que no pertenecen a un servicio se agrupan como
   `(raíz)` y no incrementan el contador de microservicios.
6. `detection_technologies` reconoce Node.js, Express, NestJS, Next.js, React,
   Vue, Python, FastAPI, Flask, Django, Java, Spring Boot, Quarkus, Micronaut, Go,
   PHP, Ruby y C#/.NET a partir de manifiestos y del `FROM` del Dockerfile.

## Extracción de evidencia

`evidences_for` recorre las líneas y aplica las señales estáticas. Cuando varias
señales coinciden en una línea, se prioriza la más específica (por ejemplo,
`insecure_tls` sobre `external_request`, o `hardcoded_secret` sobre
`external_request`). Los archivos de localización `messages*.properties` se omiten
para evitar falsos positivos léxicos. Los lockfiles (`package-lock.json`,
`yarn.lock`, `pnpm-lock.yaml`, `poetry.lock`, `cargo.lock`, `go.sum`, etc.) también
se omiten en el análisis línea a línea: sin una base de vulnerabilidades de
dependencias, cada URL `resolved` de un lockfile parecería un hallazgo CWE-829 y
solo mapea a A03, que el modelo declara no evaluada. Los manifiestos
(`package.json`, `pom.xml`, `requirements.txt`, etc.) sí se analizan.

Cada candidato usa una ventana de ±3 líneas. Si no hay señal, se evalúa el archivo
completo solo con un umbral alto (0,95) y el hallazgo se marca como no localizado y
severidad baja. La línea puede ser `null` cuando no se puede determinar.

## Modelo

- Binario: regresión logística `C=4.0`, `class_weight="balanced"`, umbral 0,55.
- OWASP 2025: One-vs-Rest con SVM calibrado, umbral 0,45 (6 categorías evaluadas).
- API 2023: One-vs-Rest con regresión logística, umbral 0,40 (4 categorías
  evaluadas; API3 se excluyó por F1 cercano al azar).
- Características: TF-IDF de palabras y caracteres + 24 variables numéricas.
- Bundle: pipelines, clases, umbrales, hashes del dataset y partición, seed,
  versión de scikit-learn y estado de categorías.

## Consistencia y severidad

Si la evidencia tiene un CWE documentado, las categorías predichas se filtran a
las que la tabla CWE–OWASP relaciona con ese CWE. Si el CWE está documentado para
OWASP pero no tiene relación API, se eliminan las categorías API para evitar
etiquetas cruzadas. Esta comprobación no sustituye la revisión manual.

La severidad es una estimación didáctica: alta para categorías de impacto
inmediato, media para el resto y baja para hallazgos sin evidencia localizada. No
es CVSS ni se deriva automáticamente de la probabilidad del modelo.

## Reportes

- `analysis.json`: los 13 campos obligatorios, resumen, servicios, tecnologías,
  cobertura de categorías, categorías demostradas y metadatos del modelo.
- `analysis.html`: tarjetas de resumen, tecnologías por servicio, tabla de
  cobertura OWASP (evaluada/no evaluada y hallazgos), secciones por servicio y
  columnas de problema, CWE, severidad, estado, evidencia y recomendación.
- `analysis.md`: resumen listo para un comentario de PR, con la frase
  «La solicitud/PR de @autor ha sido analizada» y el detalle de fragmentos.
- Consola: resumen, servicios, tecnologías, categorías demostradas y detalle de
  cada hallazgo.

## Cobertura de lenguajes y frameworks

El scanner reconoce Java, Python, JavaScript, TypeScript, Go, Ruby, PHP, C#,
Kotlin, Rust, Swift, Scala, Bash, Terraform, C/C++ y archivos de configuración.
El dataset ampliado tiene datos públicos de Java, Python, JavaScript, TypeScript,
Ruby, Go, PHP, Terraform, C#, Scala, Kotlin, Bash y Swift; Rust y C/C++ se
reconocen pero no tienen filas etiquetadas. Los frameworks se infieren de la ruta
de la regla Semgrep (Flask, Django, Express, Spring Boot, Rails, Laravel, Next.js,
FastAPI, NestJS, Angular, etc.) y de los manifiestos del proyecto analizado.

La tabla `reports/coverage_languages.csv` y `reports/coverage_frameworks.csv`
distingue **reconocido** de **validado**. Los lenguajes con pocos casos de prueba
(por ejemplo Kotlin, Bash, Swift) y los frameworks con casos controlados (Next.js,
FastAPI) no se presentan como calidad equivalente a Java/Python. El corpus sigue
siendo de fragmentos, no de servicios completos; el escaneo de repositorios
completos se valida por separado.

## Reproducibilidad

- La partición se persiste en `data/splits.csv`; entrenamiento y evaluación la
  cargan en lugar de recalcularla.
- `scripts/clean_dataset.py` registra los grupos excluidos en
  `reports/dataset_quality.json`.
- `scripts/train.py` acepta `--dataset`, `--models`, `--reports`, `--splits` y
  `--seed`.
- `scripts/run_all.sh` ejecuta el pipeline completo y los tests.
- `docs/COLAB.md` describe la ejecución en Colab.

## Límites

No hay análisis interprocedural ni de flujo entre servicios. Las categorías
contextuales (autorización por objeto/función, lógica de negocio, inventario,
monitoreo) se declaran `no evaluada`. La validación externa es obligatoria para
afirmar generalización.
