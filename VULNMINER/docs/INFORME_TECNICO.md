# Informe técnico — VULNMINER

**Asignatura:** Desarrollo de Software Seguro · **Laboratorio 1**
**Tema:** Minería de datos aplicada a la clasificación de vulnerabilidades en arquitecturas de microservicios
**Repositorio:** VULNMINER · **Dataset:** `data/vulnerabilities.csv` · **Commit:** `4632f3467ca4b226a73996e91d011741fd6ff178`
**Generado:** `2026-12-27T16:03:16.421510+00:00` con Python `3.14.10` y scikit-learn `1.9.1`.

> Documento generado por `scripts/build_report.py` a partir de los artefactos de
> `reports/`. Las cifras corresponden a la última ejecución registrada; vuelva a
> ejecutar el script después de reentrenar.

## Resumen ejecutivo

VULNMINER es una herramienta CLI que analiza proyectos de microservicios desde su
directorio raíz y clasifica hallazgos potenciales según OWASP Top 10:2025 y OWASP
API Security Top 10:2023. El componente central es un conjunto de clasificadores
supervisados (SVM lineal calibrado para el binario y
One-vs-Rest multietiqueta con SVM lineal calibrado) entrenados
con un corpus público etiquetado. Las señales estáticas se usan como variables y para
localizar evidencia; un grupo pequeño de reglas directas cubre patrones inequívocos y
funciones que ignoran el usuario, la credencial o la firma que reciben.

En la ejecución de referencia, el clasificador binario obtuvo **F1 macro 0.8847**
y **recall de la clase vulnerable 0.8908** sobre
1534 registros de prueba no vistos. Se evaluaron
**6 categorías de OWASP Top 10:2025** y **4 de API Security 2023**;
las categorías con soporte o capacidad de detección insuficiente se declaran
`no evaluada`. La matriz de confusión de prueba es `[[624, 86], [90, 734]]`. El escáner completo,
que es lo que decide un PR, señala **0.7221**
de los casos vulnerables de prueba (sección 6.8).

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

La respuesta se apoya en tres evidencias: métricas sobre una partición de prueba
persistida, una ablación contra una línea base de reglas estáticas y una prueba
funcional sobre un proyecto externo. Las tres se reportan por separado para no
confundir rendimiento sobre el corpus con generalización a repositorios reales.

## 2. Metodología SEMMA

### 2.1 Sample

El corpus se construyó a partir de OWASP Benchmark Java 1.2, OWASP Benchmark
Python 0.1, el corpus público de pruebas de `semgrep-rules` (sin ejecutar el motor
Semgrep), 10 muestras deduplicadas del docente, 9 pares de configuración y 6
casos controlados de framework. Se normalizó el código, se agruparon los fragmentos por forma
canónica y se excluyeron los grupos con etiqueta o CWE contradictorios. El
detalle de la limpieza queda en `reports/dataset_quality.json`.

- Registros depurados: **11598**; en total se excluyeron **260
  filas ambiguas o duplicadas** a lo largo de la limpieza inicial y las ampliaciones.
- Lenguajes y frameworks: ver `docs/COVERAGE.md` y `docs/VALIDATION_POLICY.md`.
  Las fuentes ampliadas son Semgrep (incluido Rust), Juliet C/C++ y ejemplos públicos
  de FastAPI/Next.js; cada una tiene licencia y procedencia en `data/licenses/` y
  `docs/FUENTES.md`.
- Duplicados por código: **0**.
- Partición persistida en `data/splits.csv`: **8399
  train / 1665 val /
  1534 test**.

| Partición | Registros | Proporción |
|---|---|---|
| train | 8399 | 0.7242 |
| val | 1665 | 0.1436 |
| test | 1534 | 0.1323 |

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
Random Forest). Todo el pipeline de transformación se serializa dentro del bundle.

### 2.4 Model

Se compararon cuatro algoritmos binarios y tres multietiqueta. La selección se
hizo sobre el conjunto de **validación** por F1 macro (desempate por recall
vulnerable o F1 micro), y los ganadores se reentrenaron con train + validación.
Las 38 pruebas quedan en `reports/model_comparison.csv`.

| Algoritmo | Hiperparámetros | Accuracy | Precision macro | Recall macro | F1 macro | Recall vulnerable |
|---|---|---|---|---|---|---|
| logistic_regression | {'C': 4.0} | 0.8420 | 0.8403 | 0.8411 | 0.8406 | 0.8504 |
| linear_svm | {'C': 2.0} | 0.8486 | 0.8471 | 0.8498 | 0.8478 | 0.8384 |
| random_forest | {'n_estimators': 150, 'max_depth': 40} | 0.8396 | 0.8591 | 0.8272 | 0.8325 | 0.9509 |
| complement_nb | {'alpha': 0.1} | 0.6565 | 0.6528 | 0.6469 | 0.6474 | 0.7424 |

| Algoritmo | Hiperparámetros | Umbral | F1 micro | F1 macro activo | Exact match |
|---|---|---|---|---|---|
| ovr_logistic_regression | {'C': 2.0} | 0.45 | 0.8695 | 0.8384 | 0.8242 |
| ovr_linear_svm | {'C': 0.5} | 0.30 | 0.8775 | 0.8409 | 0.8362 |
| ovr_complement_nb | {'alpha': 0.1} | 0.55 | 0.7500 | 0.6665 | 0.6638 |

| Algoritmo | Hiperparámetros | Umbral | F1 micro | F1 macro activo | Exact match |
|---|---|---|---|---|---|
| ovr_logistic_regression | {'C': 4.0} | 0.45 | 0.8165 | 0.7677 | 0.9465 |
| ovr_linear_svm | {'C': 0.5} | 0.30 | 0.7968 | 0.6711 | 0.9454 |
| ovr_complement_nb | {'alpha': 1.0} | 0.35 | 0.5267 | 0.4357 | 0.8788 |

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
- **Proyectos open source:** 699 fragmentos de código corriente
  asumidos seguros, solo entrenamiento.
- **Ejemplos públicos FastAPI/Next.js:** 7 filas (SSTI, autorización y versiones vulnerables de Next.js).

Procedencia, lenguaje, CWE, categorías y `split_group` se conservan para
trazabilidad. La partición no comparte códigos entre train/val/test; el test sigue
compartiendo proyectos de origen con el entrenamiento, por lo que la validación
externa es obligatoria.

## 5. Preprocesamiento y características

El vectorizador de palabras usa `max_features=60000`, `ngram_range=(1, 2)` y
`sublinear_tf=True`; el de caracteres usa `ngram_range=(3, 5)` y
`max_features=50000`. Las 22 señales estáticas cubren consultas SQL, sinks
HTML/shell/ruta, criptografía, deserialización, depuración/CORS/Docker, solicitudes
salientes, TLS, secretos, autorización, límites, asignación masiva, excepciones,
dependencias y logging. La matriz es dispersa y se serializa con el modelo.

## 6. Resultados

### 6.1 Clasificación binaria

| Partición | Registros | Accuracy | F1 macro |
|---|---|---|---|
| Entrenamiento | 7675 | 0.9890 | 0.9889 |
| Validación | 1665 | 0.8486 | 0.8478 |
| Prueba | 1534 | 0.8853 | 0.8847 |

Matriz de confusión de prueba `[safe, vuln]`: `[[624, 86], [90, 734]]`.
Recall vulnerable: **0.8908**; precision macro:
**0.8845**; F1 macro: **0.8847**.

### 6.2 OWASP Top 10:2025

Categorías evaluadas: A01:2025, A02:2025, A04:2025, A05:2025, A07:2025, A08:2025.
Categorías declaradas `no evaluada`: A03:2025, A06:2025, A09:2025, A10:2025.

### 6.3 OWASP API Security 2023

Categorías evaluadas: API10:2023, API2:2023, API7:2023, API8:2023.
Categorías declaradas `no evaluada`: API1:2023, API3:2023, API4:2023, API5:2023, API6:2023, API9:2023.

### 6.4 Evaluación por categoría

| Estándar | Categoría | Nombre | Estado | Soporte test | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| OWASP Top 10:2025 | A01:2025 | Broken Access Control | evaluada | 113 | 0.8017 | 0.8584 | 0.8291 |
| OWASP Top 10:2025 | A02:2025 | Security Misconfiguration | evaluada | 36 | 0.8235 | 0.7778 | 0.8000 |
| OWASP Top 10:2025 | A03:2025 | Software Supply Chain Failures | no evaluada | 0 | — | — | — |
| OWASP Top 10:2025 | A04:2025 | Cryptographic Failures | evaluada | 172 | 0.9326 | 0.9651 | 0.9486 |
| OWASP Top 10:2025 | A05:2025 | Injection | evaluada | 350 | 0.9359 | 0.9600 | 0.9478 |
| OWASP Top 10:2025 | A06:2025 | Insecure Design | no evaluada | 0 | — | — | — |
| OWASP Top 10:2025 | A07:2025 | Authentication Failures | evaluada | 41 | 0.7736 | 1.0000 | 0.8723 |
| OWASP Top 10:2025 | A08:2025 | Software or Data Integrity Failures | evaluada | 33 | 0.8214 | 0.6970 | 0.7541 |
| OWASP Top 10:2025 | A09:2025 | Security Logging and Alerting Failures | no evaluada | 3 | — | — | — |
| OWASP Top 10:2025 | A10:2025 | Mishandling of Exceptional Conditions | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API1:2023 | Broken Object Level Authorization | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API2:2023 | Broken Authentication | evaluada | 42 | 0.8077 | 1.0000 | 0.8936 |
| OWASP API Security Top 10:2023 | API3:2023 | Broken Object Property Level Authorization | no evaluada | 12 | — | — | — |
| OWASP API Security Top 10:2023 | API4:2023 | Unrestricted Resource Consumption | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API5:2023 | Broken Function Level Authorization | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API6:2023 | Unrestricted Access to Sensitive Business Flows | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API7:2023 | Server Side Request Forgery | evaluada | 18 | 0.6923 | 0.5000 | 0.5806 |
| OWASP API Security Top 10:2023 | API8:2023 | Security Misconfiguration | evaluada | 43 | 0.9024 | 0.8605 | 0.8810 |
| OWASP API Security Top 10:2023 | API9:2023 | Improper Inventory Management | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API10:2023 | Unsafe Consumption of APIs | evaluada | 8 | 0.5385 | 0.8750 | 0.6667 |

### 6.5 Rendimiento por lenguaje y procedencia

| Grupo | Registros | Accuracy | F1 macro | Recall vulnerable |
|---|---|---|---|---|
| C | 173 | 0.9827 | 0.9809 | 0.9833 |
| C# | 17 | 0.7647 | 0.7167 | 0.9091 |
| C++ | 54 | 1.0000 | 1.0000 | 1.0000 |
| Configuration | 30 | 0.6000 | 0.5928 | 0.6111 |
| Go | 70 | 0.8571 | 0.7486 | 0.9815 |
| Java | 497 | 0.9577 | 0.9577 | 0.9455 |
| JavaScript | 105 | 0.7333 | 0.7199 | 0.7937 |
| Kotlin | 3 | 0.6667 | 0.6667 | 0.5000 |
| PHP | 36 | 0.7778 | 0.7500 | 0.9091 |
| Python | 406 | 0.8547 | 0.8544 | 0.8311 |
| Ruby | 86 | 0.7674 | 0.7669 | 0.8333 |
| Rust | 1 | 1.0000 | 1.0000 | 1.0000 |
| Scala | 12 | 0.6667 | 0.6571 | 0.8333 |
| Terraform | 41 | 0.9024 | 0.7230 | 0.9211 |
| TypeScript | 3 | 0.3333 | 0.2500 | 0.3333 |
| Juliet Test Suite 1.3 (procedencia) | 227 | 0.9868 | 0.9861 | 0.9886 |
| OWASP Benchmark Java 1.2 (procedencia) | 409 | 0.9927 | 0.9927 | 0.9953 |
| OWASP Benchmark Python 0.1 (procedencia) | 183 | 0.9454 | 0.9411 | 0.9394 |
| Semgrep Community Rules (procedencia) | 715 | 0.7762 | 0.7582 | 0.8170 |

### 6.5.1 Cobertura de lenguajes y frameworks

La cobertura distingue **reconocido**, **con datos** y **validado**. El estado sigue la política de `docs/VALIDATION_POLICY.md`: `validated` exige soporte de prueba ≥ 30 y un límite inferior del IC bootstrap ≥ 0.50.

### Lenguajes
| Lenguaje | Registros | Soporte test | F1 macro | IC 95% inf. | IC 95% sup. | Estado |
|---|---|---|---|---|---|---|
| Java | 3545 | 497 | 0.9577 | 0.9396 | 0.9738 | validated |
| Python | 2975 | 406 | 0.8544 | 0.8177 | 0.8867 | validated |
| C | 1165 | 173 | 0.9809 | 0.9564 | 1.0000 | validated |
| JavaScript | 766 | 105 | 0.7199 | 0.6323 | 0.8056 | validated |
| Ruby | 636 | 86 | 0.7669 | 0.6700 | 0.8483 | validated |
| Go | 510 | 70 | 0.7486 | 0.6098 | 0.8728 | validated |
| C++ | 389 | 54 | 1.0000 | 1.0000 | 1.0000 | validated |
| TypeScript | 343 | 3 | 0.2500 | 0.0000 | 1.0000 | not validated |
| PHP | 290 | 36 | 0.7500 | 0.5669 | 0.8831 | validated |
| Terraform | 280 | 41 | 0.7230 | 0.4605 | 0.9376 | insufficient performance |
| Configuration | 266 | 30 | 0.5928 | 0.4000 | 0.7643 | insufficient performance |
| C# | 202 | 17 | 0.7167 | 0.4138 | 0.9247 | low support |
| Scala | 120 | 12 | 0.6571 | 0.3333 | 0.9111 | low support |
| Kotlin | 47 | 3 | 0.6667 | 0.0000 | 1.0000 | not validated |
| Bash | 32 | 0 | — | — | — | not validated |
| Rust | 26 | 1 | 1.0000 | 0.0000 | 0.0000 | not validated |
| Swift | 6 | 0 | — | — | — | not validated |

### Frameworks
| Framework | Registros | Soporte test | F1 macro | IC 95% inf. | IC 95% sup. | Estado |
|---|---|---|---|---|---|---|
| Java Servlet | 2736 | 409 | 0.9927 | 0.9851 | 1.0000 | validated |
| Python Web | 1230 | 183 | 0.9411 | 0.9046 | 0.9752 | validated |
| C | 1165 | 173 | 0.9809 | 0.9564 | 1.0000 | validated |
| Python | 927 | 115 | 0.8154 | 0.7451 | 0.8861 | validated |
| JavaScript | 520 | 86 | 0.7226 | 0.6267 | 0.8185 | validated |
| Java | 516 | 84 | 0.7974 | 0.7116 | 0.8807 | validated |
| Go | 510 | 70 | 0.7486 | 0.6098 | 0.8728 | validated |
| C++ | 389 | 54 | 1.0000 | 1.0000 | 1.0000 | validated |
| Rails | 343 | 39 | 0.6750 | 0.5010 | 0.8261 | validated |
| Ruby | 293 | 47 | 0.8278 | 0.7041 | 0.9252 | validated |
| Terraform | 280 | 41 | 0.7230 | 0.4605 | 0.9376 | insufficient performance |
| Django | 261 | 74 | 0.5996 | 0.4771 | 0.7193 | insufficient performance |
| Configuration | 255 | 29 | 0.6133 | 0.4130 | 0.7805 | low support |
| PHP | 248 | 36 | 0.7500 | 0.5669 | 0.8831 | validated |
| Flask | 246 | 12 | 0.6975 | 0.3684 | 1.0000 | low support |
| Express | 218 | 19 | 0.6833 | 0.4602 | 0.8869 | low support |
| C# | 202 | 17 | 0.7167 | 0.4138 | 0.9247 | low support |
| Spring Boot | 134 | 5 | 0.5833 | 0.1667 | 1.0000 | not validated |
| Scala | 120 | 12 | 0.6571 | 0.3333 | 0.9111 | low support |
| Pyramid | 77 | 22 | 0.8472 | 0.4762 | 1.0000 | low support |
| Kotlin | 47 | 3 | 0.6667 | 0.0000 | 1.0000 | not validated |
| Laravel | 42 | 0 | — | — | — | not validated |
| TypeScript | 41 | 3 | 0.2500 | 0.0000 | 1.0000 | not validated |
| Bash | 32 | 0 | — | — | — | not validated |
| Rust | 26 | 1 | 1.0000 | 0.0000 | 0.0000 | not validated |
| FastAPI | 10 | 0 | — | — | — | not validated |
| Angular | 8 | 0 | — | — | — | not validated |
| Next.js | 7 | 0 | — | — | — | not validated |
| Swift | 6 | 0 | — | — | — | not validated |

Los casos controlados de Next.js/FastAPI y los lenguajes con pocos casos pueden aparecer como `low support` o `not validated`; es el resultado esperado, no un defecto del modelo. El F1 alto de C/C++ procede de las plantillas regulares de Juliet y no demuestra generalización a repositorios C/C++ reales.

### 6.6 Gráficos

![Matriz de confusión](../reports/confusion_matrix.png)

*Matriz de confusión.*

![Comparación de particiones](../reports/split_comparison.png)

*Comparación de particiones.*

![F1 por categoría OWASP](../reports/owasp_category_f1.png)

*F1 por categoría OWASP.*

![F1 por categoría API](../reports/api_category_f1.png)

*F1 por categoría API.*

![Sensibilidad al umbral](../reports/threshold_sensitivity.png)

*Sensibilidad al umbral.*

![Errores por lenguaje](../reports/errors_by_language.png)

*Errores por lenguaje.*

### 6.7 Demostración funcional

El fixture de `examples/demo-microservices` se escaneó desde su raíz con la CLI. Es una demostración controlada, no un proyecto desconocido.

| Servicio | Archivos | Tecnologías |
|---|---|---|
| api-gateway | 2 | Node.js |
| auth-service | 2 | Express, Node.js |
| order-service | 2 | FastAPI, Python |
| product-service | 5 | Java, Spring Boot |
| user-service | 2 | FastAPI, Python |

Microservicios: **5** · Archivos: **14** · Hallazgos candidatos: **13**.

| Estándar | Categoría demostrada | Hallazgos |
|---|---|---|
| OWASP 2025 | A01:2025 | 2 |
| OWASP 2025 | A02:2025 | 4 |
| OWASP 2025 | A04:2025 | 2 |
| OWASP 2025 | A05:2025 | 3 |
| OWASP 2025 | A07:2025 | 1 |
| OWASP 2025 | A08:2025 | 1 |
| API 2023 | API10:2023 | 1 |
| API 2023 | API2:2023 | 1 |
| API 2023 | API7:2023 | 1 |
| API 2023 | API8:2023 | 4 |

El guion de la demostración, los comandos y la cobertura esperada están en `docs/DEMO.md`. La ejecución satisface el mínimo de 5 categorías OWASP 2025 y 4 API 2023 exigido por el PDF.

### 6.8 Escáner completo

Las métricas anteriores miden el modelo sobre fragmentos aislados. Un PR lo decide el escáner completo: evidencia por línea, reglas directas y puntuación del archivo entero desde 0.77, umbral elegido en validación con un máximo de 5 % de falsos positivos. `scripts/end_to_end.py` mide ese resultado sobre la misma partición de prueba.

| Resultado | Recall vulnerable | Falsos positivos |
|---|---|---|
| Reportado (bloquee o no) | 0.7221 | 0.1296 |
| Bloquea el PR | 0.2282 | 0.1042 |

Proyectos no usados en entrenamiento:

| Proyecto | Archivos | Señalados | Con bloqueo |
|---|---|---|---|
| SecureShop (este repositorio) | 210 | 6 | 4 |
| Spring PetClinic | 31 | 0 | 0 |
| RealWorld (seis frameworks) | 490 | 24 | 7 |
| nestjs-boilerplate | 228 | 7 | 7 |
| node-express-boilerplate | 62 | 8 | 6 |

**Ing. Cudco, PR #37:** 515 de 1000 muestras vulnerables señaladas, 382 con bloqueo. Son datos sintéticos sin ejemplos seguros, así que miden detección, no precisión. Las reglas directas se escribieron después de verlos: la cifra es optimista.

## 7. Análisis de errores

| Métrica | Valor |
|---|---|
| Registros de prueba | 1534 |
| F1 macro | 0.8847 |
| Recall vulnerable | 0.8908 |
| Errores | 176 |
| Falsos positivos | 86 |
| Falsos negativos | 90 |
| Tasa de error | 0.1147 |

| Lenguaje | Soporte | F1 macro | FP | FN |
|---|---|---|---|---|
| C | 173 | 0.9809 | 2 | 1 |
| C# | 17 | 0.7167 | 3 | 1 |
| C++ | 54 | 1.0000 | 0 | 0 |
| Configuration | 30 | 0.5928 | 5 | 7 |
| Go | 70 | 0.7486 | 9 | 1 |
| Java | 497 | 0.9577 | 7 | 14 |
| JavaScript | 105 | 0.7199 | 15 | 13 |
| Kotlin | 3 | 0.6667 | 0 | 1 |
| PHP | 36 | 0.7500 | 6 | 2 |
| Python | 406 | 0.8544 | 22 | 37 |
| Ruby | 86 | 0.7669 | 13 | 7 |
| Rust | 1 | 1.0000 | 0 | 0 |
| Scala | 12 | 0.6571 | 3 | 1 |
| Terraform | 41 | 0.7230 | 1 | 3 |
| TypeScript | 3 | 0.2500 | 0 | 2 |

Los falsos negativos concentran el riesgo operativo (vulnerabilidades no reportadas); los falsos positivos afectan la confianza y deben revisarse. La brecha entre OWASP Benchmark y Semgrep (0.98 vs 0.75 F1 macro en la ejecución de referencia) muestra que el rendimiento depende de la familia de datos; por eso se exige la validación externa.

## 8. Ablación: contribución del modelo

La línea base aplica las señales estáticas y la tabla CWE–OWASP sobre el mismo fragmento. La ablación mide si el modelo supera esa heurística.

| Tarea | Método | F1 reportado | Recall reportado |
|---|---|---|---|
| Binario | Modelo | 0.8847 | 0.8908 |
| Binario | Señales estáticas | 0.4595 | 0.1857 |
| OWASP 2025 | Modelo | 0.9104 | 0.8586 |
| OWASP 2025 | Señales estáticas | 0.3080 | 0.3303 |
| API 2023 | Modelo | 0.8261 | 0.7555 |
| API 2023 | Señales estáticas | 0.4267 | 0.2356 |

Sin las 24 variables estáticas, el F1 macro binario es `0.8385` (delta frente al modelo completo: `-0.0461`).

## 9. Validación externa

| Proyecto | Commit | Archivos | Candidatos | TP | FP | Pendientes | Revisión |
|---|---|---|---|---|---|---|---|
| spring-petclinic | 388d37d5d3cce226533390f700ccbfde332b4abe | 175 | 5 | 0 | 2 | 3 | 2 revisados |
| crapi | b5fc307f3e5f875809b095b771108ef342a33724 | 424 | 85 | 13 | 3 | 69 | 16 revisados |


Se revisaron 18 candidatos: 13 TP y 5 FP; quedan 72 pendientes. Spring PetClinic es el control seguro; crAPI es el proyecto deliberadamente vulnerable. La muestra no permite afirmar precisión global, pero muestra que el modelo recupera debilidades reales (TLS sin verificación y JKU remoto) y que las señales producen falsos positivos en constantes y endpoints. El JSON incluye el hash del modelo; el informe advierte si no coincide.

## 10. Limitaciones

- **Alcance textual:** analiza ventanas o archivos de forma independiente; no
  resuelve flujo de datos interprocedural ni contexto entre servicios.
- **Categorías contextuales:** la falta de autorización solo se detecta si la función
  recibe al usuario y no lo usa. Lo que depende de middleware, lógica de negocio,
  inventario o monitoreo requiere revisión dinámica o de arquitectura.
- **Soporte desigual:** TypeScript y Configuration tienen pocos casos de prueba;
  sus métricas no deben presentarse como equivalencia con Java/Python.
- **Independencia de proyecto:** la prueba comparte proyectos de origen con el
  entrenamiento; la generalización se apoya en la validación externa.
- **Datos:** la limpieza excluyó 19 grupos ambiguos; no se puede garantizar que el
  corpus público esté libre de otros errores de etiquetado.
- **Severidad:** es una estimación didáctica por categoría, no CVSS; no se calcula
  impacto económico ni explotabilidad.
- **Categorías excluidas:**
- `API3:2023`: Soporte público suficiente, pero F1 de validación 0.13 y de prueba 0.12: el clasificador no distingue esta categoría con evidencia suficiente. Se excluye del modelo final y se declara no evaluada; requiere datos adicionales o validación contextual.
- **Falsos positivos/negativos:** las señales estáticas pueden localizar
  coincidencias léxicas sin contexto; la revisión manual es obligatoria.

## 11. Conclusiones

El modelo obtiene **0.8847 de F1 macro** en prueba y
**0.4252** de diferencia frente a la
línea base de reglas; la ablación sin las 24 variables estáticas queda documentada en
`reports/ablation.json`. La herramienta integra el modelo serializado en una CLI que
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
- Mejorar la calibración y los umbrales por categoría; explorar embeddings de código.
- Separar la evaluación por proyecto de origen y ampliar la validación externa.
- Incorporar más frameworks y lenguajes solo después de estabilizar la cobertura actual.

## 13. Reproducibilidad

```bash
cd Laboratorio1DesarrolloSeguro/VULNMINER
python -m pip install -e .
python scripts/clean_dataset.py
python scripts/explore.py
python scripts/train.py --jobs 4
python scripts/end_to_end.py --jobs 4
python scripts/analyze_errors.py
python scripts/ablation.py --train-no-signals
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
- Documento del laboratorio `Modelo_mineria_datos.pdf`.
