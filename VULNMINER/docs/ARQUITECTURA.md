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
| `data/real_code.csv` | Código de proyectos reales, antes y después de un arreglo, y alertas etiquetadas; con su propia partición por proyecto. |
| `data/safe_projects.csv` | Proyectos open source, con su commit, de los que sale el código corriente. |
| `scripts/build_dataset.py` | Ingesta y normalización de las fuentes públicas. |
| `scripts/clean_dataset.py` | Deduplicación por código canónico, exclusión de grupos ambiguos y regeneración de la partición. |
| `scripts/add_safe_projects.py` | Añade código open source corriente como ejemplos seguros, solo para entrenamiento. |
| `scripts/add_real_code.py` | Construye `data/real_code.csv` a partir de arreglos de seguridad publicados. |
| `scripts/real_code_metrics.py` | Métricas sobre código real: pares de arreglos y alertas, con intervalos por proyecto. |
| `scripts/explore.py` | Estadísticas, tablas y visualizaciones exploratorias. |
| `scripts/train.py` | Ajuste de hiperparámetros, selección, entrenamiento final, serialización y evaluación. |
| `scripts/end_to_end.py` | Mide el escáner completo sobre la prueba y sobre proyectos, no solo el modelo. |
| `scripts/analyze_errors.py` | Análisis de FP/FN por lenguaje, procedencia y CWE. |
| `scripts/ablation.py` | Comparación contra señales estáticas y ablación de variables y de código real. |
| `scripts/plots.py` | Matriz de confusión, F1 por categoría, particiones y sensibilidad al umbral. |
| `scripts/build_report.py` | Informe técnico consolidado a partir de los artefactos. |
| `src/vulnminer/scanner.py` | Descubrimiento, evidencia, inferencia y reportes. |
| `src/vulnminer/rules.py` | Reglas directas: hallazgos que no dependen del modelo. |
| `src/vulnminer/controls.py` | Controles ausentes: funciones que reciben un usuario, una credencial o una firma y no lo usan. |
| `src/vulnminer/cli.py` | Interfaz `vulnminer scan` y códigos de salida 0/1/2. |
| `src/vulnminer/policy.py` | Política de bloqueo (`--fail-on-severity`), `result` y reporte de error. |
| `src/vulnminer/features.py` | Quita los comentarios y calcula TF-IDF de palabras/caracteres y 24 variables numéricas. |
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

## Qué se reporta de un archivo

`analyze_code` decide en este orden y deja como máximo un hallazgo por línea:

1. **Línea con evidencia.** El modelo puntúa una ventana de ±3 líneas y la reporta desde el
   umbral de aviso. Desde el de bloqueo la severidad es alta o media, según la categoría; entre
   los dos, o si ninguna categoría aplica, es baja.
2. **Regla directa** (`rules.py`). Patrones inequívocos, como SQL concatenado, una contraseña
   con MD5 o TLS sin verificar, y controles ausentes. Se reportan aunque el modelo puntúe bajo.
   Cada regla fija su severidad; las que también aparecen en código legítimo son bajas y
   no bloquean.
3. **Archivo completo.** Si nada de lo anterior bloquea, el modelo puntúa el archivo entero con
   los mismos dos umbrales. Así puede bloquear un fallo que ninguna línea delata por sí sola. El
   hallazgo señala la línea que más pesa en la ventana con mayor puntaje; si solo es un aviso y
   ya había otros, se omite. No se puntúan enteros la configuración, las plantillas Blade ni los
   archivos que solo importan o reexportan.

El modelo ignora los comentarios: ni una nota tranquilizadora ni una alarmante cambian el
puntaje. Las señales y las reglas sí ven el archivo tal como está.

### Umbrales

`train.py` los elige con código corriente de 18 proyectos, y cada fragmento lo puntúa un modelo
entrenado sin su proyecto. El de aviso es el puntaje que solo supera el 5 % de esos fragmentos;
el de bloqueo, el 1 %. Ambos viajan en el bundle, y `vulnminer` rechaza con un error los modelos
anteriores, que no los traen.

## Controles ausentes

Un `get_invoice(actor, id)` que nunca mira `actor` no contiene ningún patrón peligroso: lo
que falta es la comprobación. `controls.py` lo busca por estructura, comparando los
parámetros que recibe una función con los que usa.

| La función ignora… | CWE | Severidad |
|---|---|---|
| una contraseña, un token o un código | 287 | alta |
| al usuario, y recibe el id de un objeto | 639 | alta |
| al usuario, pero no se ve un id o hay una anotación de permisos | 639 | baja |
| una firma o un resumen | 345 | media |

No se señala una función si:

- el nombre del parámetro empieza por `_`, la convención para «sin usar a propósito»;
- siempre deniega (`return false`, `throw`);
- otro impone su firma: `@Override`, políticas de Laravel, fixtures de pytest;
- comprueba el permiso con la sesión: `$this->authorize(...)`, `req.user`.

Cubre Python (con `ast`), Java, JavaScript, TypeScript y PHP. No ve los controles que están
fuera de la función: middleware, guards o configuración de rutas.

El autor del PR elige el código que se analiza, así que ninguna entrada debe colgar el
escáner: las líneas largas se miran por tramos y el trabajo por archivo está acotado.

## Modelo

- Binario: regresión logística (`C=4.0`, `class_weight="balanced"`); avisa desde 0,613 y
  bloquea desde 0,788.
- OWASP 2025: One-vs-Rest con SVM lineal calibrado (`C=0.25`, umbral 0,35; 6 categorías
  evaluadas).
- API 2023: One-vs-Rest con SVM lineal calibrado (`C=0.5`, umbral 0,30; 4 categorías
  evaluadas; API3 se excluyó por F1 cercano al azar).
- Características: TF-IDF de palabras y caracteres + 24 variables numéricas.
- Bundle: pipelines, clases, umbrales, hashes de los datos y la partición, seed,
  versión de scikit-learn y estado de categorías.

## Consistencia y severidad

Si la evidencia tiene un CWE documentado, las categorías predichas se filtran a
las que la tabla CWE–OWASP relaciona con ese CWE. Si el CWE está documentado para
OWASP pero no tiene relación API, se eliminan las categorías API para evitar
etiquetas cruzadas. Esta comprobación no sustituye la revisión manual.

La severidad es una estimación didáctica: alta para categorías de impacto
inmediato, media para el resto y baja si el puntaje no llega al umbral de bloqueo o ninguna
categoría aplica. No es CVSS.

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
El corpus curado tiene datos públicos de todos ellos; el código real, de Java, Python,
JavaScript, TypeScript, PHP, Go, Ruby, C#, Kotlin y Scala. Los frameworks se infieren de la ruta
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
- `scripts/train.py` acepta `--dataset`, `--real-code`, `--models`, `--reports`, `--splits` y
  `--seed`.
- `scripts/run_all.sh` ejecuta el pipeline completo y los tests.
- `docs/COLAB.md` describe la ejecución en Colab.

## Límites

No hay análisis interprocedural ni de flujo entre servicios. Las categorías
contextuales (autorización por objeto/función, lógica de negocio, inventario,
monitoreo) se declaran `no evaluada`. La validación externa es obligatoria para
afirmar generalización.
