# Fuentes y muestreo

El conjunto de datos (`data/vulnerabilities.csv`) integra múltiples repositorios públicos etiquetados con CWE para cubrir varios lenguajes de programación (Java, Python, JavaScript, TypeScript) y archivos de configuración, además de ejemplos controlados trazables. **No se ejecuta ninguna herramienta SAST externa ni LLM en el flujo de clasificación.**

## 1. OWASP Benchmark Java 1.2

- **Repositorio:** <https://github.com/OWASP-Benchmark/BenchmarkJava>
- **Commit fijado:** `10dfcc54ad02dcfcb358b0ba4a0fef8c919a6d17`
- **Etiquetas:** `expectedresults-1.2.csv` (caso, categoría, vulnerabilidad real y CWE).
- **Código:** `src/main/java/org/owasp/benchmark/testcode/BenchmarkTest*.java` (2.736 archivos conservados).
- **Limpieza:** se normalizaron los identificadores `BenchmarkTest*`, rutas que revelaban la categoría (`/sqli-00/`, etc.), `package` y comentarios.
- **Licencia:** GNU GPL v2 (`data/licenses/OWASP_Benchmark_LICENSE`).

## 2. OWASP Benchmark Python 0.1

- **Repositorio:** <https://github.com/OWASP-Benchmark/BenchmarkPython>
- **Commit fijado:** `f1291485808b66e20ddb6b01b10dc71b3df8c8ba`
- **Etiquetas:** `expectedresults-0.1.csv` (1.230 archivos Python etiquetados como vulnerables o seguros con su CWE).
- **Código:** `testcode/BenchmarkTest*.py`.
- **Limpieza:** se eliminaron cabeceras de licencia, comentarios, nombres `BenchmarkTest*` y segmentos de ruta que pudieran filtrar la categoría.
- **Licencia:** GNU GPL v3 (`data/licenses/OWASP_BenchmarkPython_LICENSE`).

## 3. Repositorio público de casos de prueba con CWE (`semgrep/semgrep-rules`)

- **Repositorio:** <https://github.com/semgrep/semgrep-rules>
- **Commit fijado:** `a5ad1714f00c9f7fde980cab0ea1d6dc6d414fd2`
- **Uso estricto:** utilizado **exclusivamente como corpus público de fragmentos de código fuente etiquetados con CWE** (archivos de prueba comunitarios en Python, JavaScript, TypeScript, Java, Dockerfile, YAML, `.properties` y XML). El motor Semgrep **no se instala ni se ejecuta** en ninguna etapa del proyecto.
- **Extracción y limpieza:** a partir de los metadatos CWE de cada archivo `.yaml` y los bloques anotados (`ruleid:` → vulnerable, `ok:` → seguro) en su archivo de prueba asociado, se extrajeron ventanas de código limpias eliminando por completo todos los comentarios de anotación para evitar filtración de etiquetas. Cada archivo de regla conforma un `split_group` único.
- **Aporte:** 3.236 registros únicos deduplicados en Python, Java, JavaScript, TypeScript y Configuración.
- **Licencia:** Semgrep Rules License v1.0 (`data/licenses/Semgrep_Rules_LICENSE`).

## 4. Dataset del docente (muestra deduplicada)

- `referencia-profesor/code_vulnerabilities.csv` contenía 1.000 filas reducibles a 10 fragmentos exactos únicos (5 SQLi en Python, 5 XSS en JavaScript, sin clase segura).
- Se incorporan únicamente las 10 muestras únicas deduplicadas exclusivamente en el conjunto de entrenamiento (`provenance=Dataset profesor (muestra deduplicada)`).

## 5. Casos controlados de configuración (`synthetic-controlled`)

- 9 pares controlados (5 vulnerables, 4 seguros) de archivos `application.yml`, `application.properties` y `docker-compose.yml` con `synthetic=true`.
- Se usan únicamente en entrenamiento y quedan **excluidos del conjunto de prueba independiente**.

## Distribución actual (verificada en los reportes de expansión y `data/splits.csv`)

- **Total depurado:** 11.598 registros (`5.749` vulnerables, `5.849` seguros; `0` códigos duplicados).
- **Limpieza inicial:** 19 grupos (38 filas) del corpus original se excluyeron por etiquetas o CWE contradictorios (`reports/dataset_quality.json`).
- **Ampliaciones:** 2.307 filas del corpus Semgrep, 1.554 funciones de Juliet C/C++, 26 filas Rust y 7 casos públicos de FastAPI/Next.js. La depuración descartó 178 + 44 filas ambiguas o duplicadas (`reports/expansion_report.json`, `reports/juliet_report.json`, `reports/rust_report.json`, `reports/framework_public_report.json`).
- **Por fuente:**
  - `Semgrep Community Rules`: 5.347 (incluye Rust)
  - `OWASP Benchmark Java 1.2`: 2.736
  - `Juliet Test Suite 1.3`: 1.554
  - `OWASP Benchmark Python 0.1`: 1.230
  - `Proyectos open source (asumidos seguros)`: 699
  - `synthetic-controlled`: 15 (9 configuraciones + 6 casos Next.js/FastAPI)
  - `Dataset profesor (muestra deduplicada)`: 10
  - `Public framework examples`: 7
- **Por lenguaje:**
  - `Java`: 3.545 · `Python`: 2.975 · `C`: 1.165 · `JavaScript`: 766 · `Ruby`: 636 · `Go`: 510 · `C++`: 389 · `TypeScript`: 343 · `PHP`: 290 · `Terraform`: 280 · `Configuration`: 266 · `C#`: 202 · `Scala`: 120 · `Kotlin`: 47 · `Bash`: 32 · `Rust`: 26 · `Swift`: 6

Los frameworks se infieren de la ruta de la regla o del manifiesto: Flask, Django, Express, Spring Boot, Rails, Laravel, Next.js, FastAPI, NestJS, Angular, etc. La cobertura y su estado de validación se detallan en `docs/COVERAGE.md` y `docs/VALIDATION_POLICY.md`.

## Procedimiento de muestreo y partición

1. Los registros se normalizan por código canónico, se agrupan y se fusionan si coinciden etiqueta y CWE; los grupos contradictorios se excluyen y quedan registrados.
2. Los registros públicos se dividen en **70% entrenamiento (7.675 públicos + 25 filas docente/sintéticas + 699 asumidas seguras = 8.399 en el manifiesto) / 15% validación (1.665) / 15% prueba (1.534)** mediante partición estratificada por `(fuente, lenguaje, categoría)` y **agrupada por `split_group`** (`random_state=42`). La asignación se persiste en `data/splits.csv`; no comparte códigos entre conjuntos.
3. Las 10 muestras del docente y los 15 casos controlados se agregan exclusivamente a entrenamiento; la validación y la prueba contienen únicamente datos públicos no vistos.
4. Solo se entrenan y evalúan categorías con soporte suficiente y capacidad de discriminación demostrada: **6 categorías de OWASP Top 10:2025** (`A01, A02, A04, A05, A07, A08`) y **4 de OWASP API Security Top 10:2023** (`API2, API7, API8, API10`). `API3:2023` se excluye por F1 cercano al azar; las demás se declaran **`no evaluada`**. La partición es por archivo/regla, no por proyecto de origen.

## 6. Juliet Test Suite 1.3 (C/C++)

- **Repositorios:** [`arichardson/juliet-test-suite-c`](https://github.com/arichardson/juliet-test-suite-c) y [`snyk-schmidtty/juliet-test-suite-cpp`](https://github.com/snyk-schmidtty/juliet-test-suite-cpp), importados del NIST SARD.
- **Licencia:** dominio público / CC0 1.0 (`data/licenses/Juliet_CC0_LICENSE`).
- **Extracción:** `scripts/add_juliet.py` selecciona hasta 3 archivos por CWE y hasta 4 funciones `bad`/`good` por archivo; el CWE sale del directorio y la etiqueta del nombre de la función. Cada archivo es un `split_group`.
- **Aporte:** 1.554 funciones (C 1.165, C++ 389). Muchas corresponden a seguridad de memoria (CWE-119/120/121/122/416/476/787); esas filas entrenan el clasificador binario pero no tienen categoría OWASP porque el mapeo no es defendible. Las que sí están mapeadas (CWE-78/79/89/114/134/256/259/319/321/327/328/338/400/770) aportan categorías.

## 7. Rust desde Semgrep

- **Fuente:** reglas y tests Rust de `semgrep/semgrep-rules` en el commit fijado.
- **Aporte:** 26 filas (20 vulnerables, 6 seguras); CWE-295, CWE-328, CWE-807, CWE-242, CWE-921.
- **Límite:** soporte de prueba insuficiente; el lenguaje se reconoce, pero no se presenta como validado.

## 8. Ejemplos públicos FastAPI y Next.js

- **FastAPI:** [TheWation/PythonSSTI](https://github.com/TheWation/PythonSSTI) (SSTI, CWE-1336) y [MattUebel/vulnerability-example](https://github.com/MattUebel/vulnerability-example) (CWE-863). Licencias en `data/licenses/FastAPI_*_LICENSE`.
- **Next.js:** versiones vulnerables/seguras de `next` para CVE-2025-29927 y CVE-2024-34351, contrastadas con avisos públicos. No se redistribuye código de Next.js; véase `data/licenses/Nextjs_Public_Notice`.
- **Aporte:** 10 filas FastAPI y 7 Next.js, incluyendo casos controlados de entrenamiento.
- **Límite:** soporte de prueba muy bajo; se marcan `low support` o `not validated`.

## 9. Proyectos open source (asumidos seguros)

- **Motivo:** las demás fuentes son fragmentos cortos escritos para mostrar un fallo o su arreglo. Sin código de aplicación corriente, el modelo marcaba como vulnerable buena parte de los archivos normales.
- **Proyectos y commits fijados:** [nestjs/nest](https://github.com/nestjs/nest) `sample/` (`ae947f4d`), [fastapi/fastapi](https://github.com/fastapi/fastapi) `docs_src/` (`0ec24097`), [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template) (`7578e890`), [spring-projects/spring-data-examples](https://github.com/spring-projects/spring-data-examples) `jpa/`, `web/`, `rest/` (`7747029e`) y [expressjs/express](https://github.com/expressjs/express) `examples/`, `lib/` (`43fca52d`).
- **Licencias:** MIT y Apache 2.0 (`data/licenses/`).
- **Extracción:** `scripts/add_safe_projects.py` toma hasta 200 ventanas de 60 líneas por proyecto, sin pruebas ni cabeceras de licencia, y descarta todo archivo con una señal de riesgo o una regla directa.
- **Aporte:** 699 filas (TypeScript 256, Python 219, Java 166, JavaScript 58).
- **Límite:** la etiqueta «seguro» es un supuesto, nadie auditó estos archivos. Por eso se usan **solo en entrenamiento** y nunca cuentan en validación ni en prueba.
- El código de este repositorio y los proyectos de `docs/VALIDACION_EXTERNA.md` quedan fuera del corpus, para poder medir falsas alarmas sobre código no visto.

## Limitaciones de las fuentes

- Los benchmarks OWASP y los archivos de prueba de `semgrep-rules` consisten en casos curados más cortos y regulares que repositorios productivos completos; por ello la evaluación sobre proyectos de microservicios externos sigue siendo indispensable.
- TypeScript (87 registros etiquetados), Configuration (262), Kotlin (47), Bash (32) y Swift (6) tienen poco volumen; sus métricas de prueba no deben generalizarse.
- Los frameworks Next.js y FastAPI incluyen casos controlados de entrenamiento sin contraparte de prueba independiente; la cobertura de framework no equivale a validación.
- Categorías dependientes de autorización por objeto/función (`API1`, `API5`), lógica de negocio (`A06`, `API6`), inventario (`API9`), cadena de suministro (`A03`), logging (`A09`), condiciones excepcionales (`A10`) o límites de consumo (`API4`) quedan declaradas como `no evaluada` al no contar con soporte público suficiente en prueba.
