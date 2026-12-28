# Informe técnico — VULNMINER

**Asignatura:** Desarrollo de Software Seguro · **Laboratorio 1**
**Tema:** Minería de datos aplicada a la clasificación de vulnerabilidades en arquitecturas de microservicios
**Repositorio:** VULNMINER · **Dataset:** `data/vulnerabilities.csv` · **Commit:** `7bd70e071b4d8a36ed451c80546f2f7d81e0f48d`
**Generado:** `2026-12-28T01:12:53.042427+00:00` con Python `3.14.10` y scikit-learn `1.9.1`.

> Documento generado por `scripts/build_report.py` a partir de los artefactos de
> `reports/`. Las cifras corresponden a la última ejecución registrada; vuelva a
> ejecutar el script después de reentrenar.

## Resumen ejecutivo

VULNMINER es una herramienta CLI que analiza proyectos de microservicios desde su
directorio raíz y clasifica hallazgos potenciales según OWASP Top 10:2025 y OWASP
API Security Top 10:2023. El componente central es un conjunto de clasificadores
supervisados (regresión logística para el binario y
One-vs-Rest multietiqueta con SVM lineal calibrado) entrenados
con un corpus público etiquetado. Las señales estáticas se usan como variables y para
localizar evidencia; un grupo pequeño de reglas directas cubre patrones inequívocos y
funciones que ignoran el usuario, la credencial o la firma que reciben.

En la ejecución de referencia, el clasificador binario obtuvo **F1 macro 0.8259**
y **recall de la clase vulnerable 0.8519** sobre
1534 registros de prueba no vistos. Se evaluaron
**6 categorías de OWASP Top 10:2025** y **4 de API Security 2023**;
las categorías con soporte o capacidad de detección insuficiente se declaran
`no evaluada`. La matriz de confusión de prueba es `[[567, 143], [122, 702]]`. El escáner completo,
que es lo que decide un PR, señala **0.7379**
de los casos vulnerables de prueba (sección 6.8). En arreglos de fallos reales de proyectos no
vistos, el modelo puntúa más la versión vulnerable en **0.6321**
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

- Registros depurados: **14085**; en total se excluyeron **260
  filas ambiguas o duplicadas** a lo largo de la limpieza inicial y las ampliaciones.
- Lenguajes y frameworks: ver `docs/COVERAGE.md` y `docs/VALIDATION_POLICY.md`.
  Las fuentes ampliadas son Semgrep (incluido Rust), Juliet C/C++ y ejemplos públicos
  de FastAPI/Next.js; cada una tiene licencia y procedencia en `data/licenses/` y
  `docs/FUENTES.md`.
- Duplicados por código: **0**.
- Partición persistida en `data/splits.csv`: **10886
  train / 1665 val /
  1534 test**.

| Partición | Registros | Proporción |
|---|---|---|
| train | 10886 | 0.7729 |
| val | 1665 | 0.1182 |
| test | 1534 | 0.1089 |

Los fragmentos curados son cortos y regulares. Para que el modelo vea código como el de un PR,
`data/real_code.csv` añade 33007 fragmentos de proyectos reales con su
propia partición por proyecto: 20272 train / 4429 val /
8306 test. Son fragmentos de hasta 7 líneas: la misma zona antes y después de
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

| Algoritmo | Hiperparámetros | F1 macro | Pares reales | AUC alertas | Promedio |
|---|---|---|---|---|---|
| logistic_regression | {'C': 4.0} | 0.7866 | 0.6397 | 0.7148 | 0.7137 |
| linear_svm | {'C': 0.5} | 0.7820 | 0.6480 | 0.7020 | 0.7107 |
| random_forest | {'n_estimators': 150, 'max_depth': 40} | 0.7706 | 0.6029 | 0.6678 | 0.6804 |
| complement_nb | {'alpha': 1.0} | 0.5869 | 0.6104 | 0.6944 | 0.6306 |

| Algoritmo | Hiperparámetros | Umbral | F1 micro | F1 macro activo | Exact match |
|---|---|---|---|---|---|
| ovr_logistic_regression | {'C': 2.0} | 0.45 | 0.8520 | 0.8193 | 0.7959 |
| ovr_linear_svm | {'C': 0.25} | 0.35 | 0.8637 | 0.8307 | 0.8122 |
| ovr_complement_nb | {'alpha': 0.1} | 0.55 | 0.7380 | 0.6911 | 0.6124 |

| Algoritmo | Hiperparámetros | Umbral | F1 micro | F1 macro activo | Exact match |
|---|---|---|---|---|---|
| ovr_logistic_regression | {'C': 4.0} | 0.35 | 0.7655 | 0.7221 | 0.9269 |
| ovr_linear_svm | {'C': 0.5} | 0.30 | 0.7820 | 0.7403 | 0.9389 |
| ovr_complement_nb | {'alpha': 0.1} | 0.55 | 0.6146 | 0.5726 | 0.8668 |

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
- **Proyectos open source:** 3186 fragmentos de código corriente
  de 18 proyectos, asumidos seguros, solo entrenamiento.
- **Código real:** 33007 fragmentos de CVEfixes, JsVul, GitHub Advisory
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

| Partición | Registros | Accuracy | F1 macro |
|---|---|---|---|
| Entrenamiento | 7675 | 0.9130 | 0.9122 |
| Validación | 1665 | 0.7880 | 0.7866 |
| Prueba | 1534 | 0.8272 | 0.8259 |

Matriz de confusión de prueba `[safe, vuln]`: `[[567, 143], [122, 702]]`.
Recall vulnerable: **0.8519**; precision macro:
**0.8269**; F1 macro: **0.8259**.

### 6.2 OWASP Top 10:2025

Categorías evaluadas: A01:2025, A02:2025, A04:2025, A05:2025, A07:2025, A08:2025.
Categorías declaradas `no evaluada`: A03:2025, A06:2025, A09:2025, A10:2025.

### 6.3 OWASP API Security 2023

Categorías evaluadas: API10:2023, API2:2023, API7:2023, API8:2023.
Categorías declaradas `no evaluada`: API1:2023, API3:2023, API4:2023, API5:2023, API6:2023, API9:2023.

### 6.4 Evaluación por categoría

| Estándar | Categoría | Nombre | Estado | Soporte test | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| OWASP Top 10:2025 | A01:2025 | Broken Access Control | evaluada | 113 | 0.8393 | 0.8319 | 0.8356 |
| OWASP Top 10:2025 | A02:2025 | Security Misconfiguration | evaluada | 36 | 0.9032 | 0.7778 | 0.8358 |
| OWASP Top 10:2025 | A03:2025 | Software Supply Chain Failures | no evaluada | 0 | — | — | — |
| OWASP Top 10:2025 | A04:2025 | Cryptographic Failures | evaluada | 172 | 0.9244 | 0.9244 | 0.9244 |
| OWASP Top 10:2025 | A05:2025 | Injection | evaluada | 350 | 0.9456 | 0.9429 | 0.9442 |
| OWASP Top 10:2025 | A06:2025 | Insecure Design | no evaluada | 0 | — | — | — |
| OWASP Top 10:2025 | A07:2025 | Authentication Failures | evaluada | 41 | 0.7692 | 0.9756 | 0.8602 |
| OWASP Top 10:2025 | A08:2025 | Software or Data Integrity Failures | evaluada | 33 | 0.7429 | 0.7879 | 0.7647 |
| OWASP Top 10:2025 | A09:2025 | Security Logging and Alerting Failures | no evaluada | 3 | — | — | — |
| OWASP Top 10:2025 | A10:2025 | Mishandling of Exceptional Conditions | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API1:2023 | Broken Object Level Authorization | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API2:2023 | Broken Authentication | evaluada | 42 | 0.7778 | 1.0000 | 0.8750 |
| OWASP API Security Top 10:2023 | API3:2023 | Broken Object Property Level Authorization | no evaluada | 12 | — | — | — |
| OWASP API Security Top 10:2023 | API4:2023 | Unrestricted Resource Consumption | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API5:2023 | Broken Function Level Authorization | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API6:2023 | Unrestricted Access to Sensitive Business Flows | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API7:2023 | Server Side Request Forgery | evaluada | 18 | 0.8235 | 0.7778 | 0.8000 |
| OWASP API Security Top 10:2023 | API8:2023 | Security Misconfiguration | evaluada | 43 | 1.0000 | 0.7907 | 0.8831 |
| OWASP API Security Top 10:2023 | API9:2023 | Improper Inventory Management | no evaluada | 0 | — | — | — |
| OWASP API Security Top 10:2023 | API10:2023 | Unsafe Consumption of APIs | evaluada | 8 | 0.4167 | 0.6250 | 0.5000 |

### 6.5 Rendimiento por lenguaje y procedencia

| Grupo | Registros | Accuracy | F1 macro | Recall vulnerable |
|---|---|---|---|---|
| C | 173 | 0.9538 | 0.9490 | 0.9333 |
| C# | 17 | 0.8824 | 0.8583 | 1.0000 |
| C++ | 54 | 1.0000 | 1.0000 | 1.0000 |
| Configuration | 30 | 0.6000 | 0.5694 | 0.7222 |
| Go | 70 | 0.7286 | 0.6064 | 0.8333 |
| Java | 497 | 0.8954 | 0.8950 | 0.9222 |
| JavaScript | 105 | 0.6286 | 0.6081 | 0.7143 |
| Kotlin | 3 | 1.0000 | 1.0000 | 1.0000 |
| PHP | 36 | 0.7500 | 0.7243 | 0.8636 |
| Python | 406 | 0.7931 | 0.7918 | 0.8082 |
| Ruby | 86 | 0.6744 | 0.6742 | 0.6667 |
| Rust | 1 | 1.0000 | 1.0000 | 1.0000 |
| Scala | 12 | 0.7500 | 0.7333 | 1.0000 |
| Terraform | 41 | 0.8293 | 0.5632 | 0.8684 |
| TypeScript | 3 | 0.3333 | 0.2500 | 0.3333 |
| Juliet Test Suite 1.3 (procedencia) | 227 | 0.9648 | 0.9629 | 0.9545 |
| OWASP Benchmark Java 1.2 (procedencia) | 409 | 0.9315 | 0.9311 | 0.9763 |
| OWASP Benchmark Python 0.1 (procedencia) | 183 | 0.8525 | 0.8458 | 0.8939 |
| Semgrep Community Rules (procedencia) | 715 | 0.7175 | 0.6953 | 0.7691 |

### 6.5.1 Cobertura de lenguajes y frameworks

La cobertura distingue **reconocido**, **con datos** y **validado**. El estado sigue la política de `docs/VALIDATION_POLICY.md`: `validated` exige soporte de prueba ≥ 30 y un límite inferior del IC bootstrap ≥ 0.50.

### Lenguajes
| Lenguaje | Registros | Soporte test | F1 macro | IC 95% inf. | IC 95% sup. | Estado |
|---|---|---|---|---|---|---|
| Java | 3806 | 497 | 0.8950 | 0.8660 | 0.9206 | validated |
| Python | 3468 | 406 | 0.7918 | 0.7500 | 0.8299 | validated |
| TypeScript | 1209 | 3 | 0.2500 | 0.0000 | 1.0000 | not validated |
| C | 1165 | 173 | 0.9490 | 0.9071 | 0.9805 | validated |
| Ruby | 826 | 86 | 0.6742 | 0.5731 | 0.7654 | validated |
| JavaScript | 820 | 105 | 0.6081 | 0.5077 | 0.6978 | validated |
| Go | 710 | 70 | 0.6064 | 0.4722 | 0.7281 | insufficient performance |
| PHP | 519 | 36 | 0.7243 | 0.5500 | 0.8584 | validated |
| C# | 396 | 17 | 0.8583 | 0.6132 | 1.0000 | low support |
| C++ | 389 | 54 | 1.0000 | 1.0000 | 1.0000 | validated |
| Terraform | 280 | 41 | 0.5632 | 0.4225 | 0.7657 | insufficient performance |
| Configuration | 266 | 30 | 0.5694 | 0.3659 | 0.7322 | insufficient performance |
| Scala | 120 | 12 | 0.7333 | 0.4126 | 0.9182 | low support |
| Kotlin | 47 | 3 | 1.0000 | 1.0000 | 1.0000 | not validated |
| Bash | 32 | 0 | — | — | — | not validated |
| Rust | 26 | 1 | 1.0000 | 0.0000 | 0.0000 | not validated |
| Swift | 6 | 0 | — | — | — | not validated |

### Frameworks
| Framework | Registros | Soporte test | F1 macro | IC 95% inf. | IC 95% sup. | Estado |
|---|---|---|---|---|---|---|
| Java Servlet | 2736 | 409 | 0.9311 | 0.9045 | 0.9553 | validated |
| Python Web | 1230 | 183 | 0.8458 | 0.7914 | 0.8953 | validated |
| C | 1165 | 173 | 0.9490 | 0.9071 | 0.9805 | validated |
| Python | 927 | 115 | 0.7579 | 0.6719 | 0.8343 | validated |
| JavaScript | 520 | 86 | 0.5965 | 0.4865 | 0.7014 | insufficient performance |
| Java | 516 | 84 | 0.7381 | 0.6426 | 0.8214 | validated |
| Go | 510 | 70 | 0.6064 | 0.4722 | 0.7281 | insufficient performance |
| C++ | 389 | 54 | 1.0000 | 1.0000 | 1.0000 | validated |
| Rails | 343 | 39 | 0.6631 | 0.5010 | 0.8019 | validated |
| Ruby | 293 | 47 | 0.6756 | 0.5300 | 0.7966 | validated |
| Terraform | 280 | 41 | 0.5632 | 0.4225 | 0.7657 | insufficient performance |
| Django | 261 | 74 | 0.6530 | 0.5346 | 0.7602 | validated |
| Configuration | 255 | 29 | 0.5894 | 0.3895 | 0.7583 | low support |
| PHP | 248 | 36 | 0.7243 | 0.5500 | 0.8584 | validated |
| Flask | 246 | 12 | 0.7000 | 0.4000 | 1.0000 | low support |
| Express | 218 | 19 | 0.6316 | 0.3667 | 0.8403 | low support |
| C# | 202 | 17 | 0.8583 | 0.6132 | 1.0000 | low support |
| Spring Boot | 134 | 5 | 0.2857 | 0.0000 | 0.4444 | not validated |
| Scala | 120 | 12 | 0.7333 | 0.4126 | 0.9182 | low support |
| Pyramid | 77 | 22 | 0.5417 | 0.3714 | 0.7708 | low support |
| Kotlin | 47 | 3 | 1.0000 | 1.0000 | 1.0000 | not validated |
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
| OWASP 2025 | A01:2025 | 1 |
| OWASP 2025 | A02:2025 | 3 |
| OWASP 2025 | A04:2025 | 2 |
| OWASP 2025 | A05:2025 | 3 |
| OWASP 2025 | A07:2025 | 1 |
| OWASP 2025 | A08:2025 | 1 |
| API 2023 | API10:2023 | 1 |
| API 2023 | API2:2023 | 1 |
| API 2023 | API7:2023 | 1 |
| API 2023 | API8:2023 | 3 |

El guion de la demostración, los comandos y la cobertura esperada están en `docs/DEMO.md`. La ejecución satisface el mínimo de 5 categorías OWASP 2025 y 4 API 2023 exigido por el PDF.

### 6.8 Escáner completo

Las métricas anteriores miden el modelo sobre fragmentos aislados. Un PR lo decide el escáner completo: evidencia por línea, reglas directas y puntuación del archivo entero. El modelo avisa desde 0.61 y bloquea desde 0.79, los puntajes que solo superan el 5 % y el 1 % del código corriente de proyectos que no vio. `scripts/end_to_end.py` mide ese resultado sobre la misma partición de prueba.

| Resultado | Recall vulnerable | Falsos positivos |
|---|---|---|
| Reportado (bloquee o no) | 0.7379 | 0.2324 |
| Bloquea el PR | 0.4794 | 0.1254 |

En 2178 arreglos reales de prueba bloquea 0.1006 de las versiones vulnerables y 0.0505 de las ya corregidas.

Proyectos no usados en entrenamiento:

| Proyecto | Archivos | Señalados | Con bloqueo |
|---|---|---|---|
| SecureShop (este repositorio) | 210 | 1 | 0 |
| Spring PetClinic Microservices | 175 | 1 | 0 |
| RealWorld (seis frameworks) | 490 | 12 | 4 |
| nestjs-boilerplate | 228 | 4 | 1 |
| node-express-boilerplate | 62 | 4 | 0 |
| BookStack | 1288 | 25 | 7 |
| Halo | 1982 | 22 | 4 |
| Immich | 873 | 28 | 10 |
| Mealie | 711 | 20 | 8 |
| Apollo | 675 | 6 | 4 |
| Firefly III | 1939 | 21 | 9 |
| Ghostfolio | 1004 | 9 | 1 |
| Paperless-ngx | 529 | 24 | 5 |

**Ing. Cudco, PR #37:** 859 de 1000 muestras vulnerables señaladas, 655 con bloqueo. Son datos sintéticos sin ejemplos seguros, así que miden detección, no precisión. Las reglas directas se escribieron después de verlos: la cifra es optimista.

### 6.9 Código de proyectos reales

`data/real_code.csv` reúne 33007 fragmentos de proyectos reales, repartidos por proyecto: ninguno de los de prueba aparece en entrenamiento. Aquí 0,5 equivale al azar.

| Conjunto | Medida | Resultado | IC 95 % |
|---|---|---|---|
| Arreglos reales: 2178 pares, 526 proyectos | Puntúa más la versión vulnerable | 0.6321 | 0.6064 a 0.6594 |
| Alertas de Semgrep: 250 reales, 3425 falsas alarmas | AUC | 0.6914 | 0.6105 a 0.7705 |
| Señales propias: 68 reales, 207 falsas alarmas | AUC | 0.5898 | 0.4115 a 0.7549 |

Las dos versiones de un arreglo son casi iguales, así que esta medida es mucho más exigente que la partición curada y más parecida a revisar un PR.

## 7. Análisis de errores

| Métrica | Valor |
|---|---|
| Registros de prueba | 1534 |
| F1 macro | 0.8259 |
| Recall vulnerable | 0.8519 |
| Errores | 265 |
| Falsos positivos | 143 |
| Falsos negativos | 122 |
| Tasa de error | 0.1728 |

| Lenguaje | Soporte | F1 macro | FP | FN |
|---|---|---|---|---|
| C | 173 | 0.9490 | 4 | 4 |
| C# | 17 | 0.8583 | 2 | 0 |
| C++ | 54 | 1.0000 | 0 | 0 |
| Configuration | 30 | 0.5694 | 7 | 5 |
| Go | 70 | 0.6064 | 10 | 9 |
| Java | 497 | 0.8950 | 32 | 20 |
| JavaScript | 105 | 0.6081 | 21 | 18 |
| Kotlin | 3 | 1.0000 | 0 | 0 |
| PHP | 36 | 0.7243 | 6 | 3 |
| Python | 406 | 0.7918 | 42 | 42 |
| Ruby | 86 | 0.6742 | 14 | 14 |
| Rust | 1 | 1.0000 | 0 | 0 |
| Scala | 12 | 0.7333 | 3 | 0 |
| Terraform | 41 | 0.5632 | 2 | 5 |
| TypeScript | 3 | 0.2500 | 0 | 2 |

Los falsos negativos concentran el riesgo operativo (vulnerabilidades no reportadas); los falsos positivos afectan la confianza y deben revisarse. El F1 macro va de 0.70 en Semgrep Community Rules a 0.96 en Juliet Test Suite 1.3. El rendimiento depende de la familia de datos; por eso se mide también sobre código real y proyectos externos.

## 8. Ablación: contribución del modelo

La línea base aplica las señales estáticas y la tabla CWE–OWASP sobre el mismo fragmento. La ablación mide si el modelo supera esa heurística.

| Tarea | Método | F1 reportado | Recall reportado |
|---|---|---|---|
| Binario | Modelo | 0.8259 | 0.8519 |
| Binario | Señales estáticas | 0.4595 | 0.1857 |
| OWASP 2025 | Modelo | 0.9051 | 0.8608 |
| OWASP 2025 | Señales estáticas | 0.3080 | 0.3303 |
| API 2023 | Modelo | 0.8333 | 0.7645 |
| API 2023 | Señales estáticas | 0.4267 | 0.2356 |

El mismo algoritmo, reentrenado sin un ingrediente cada vez (en código real, 0,5 equivale al azar):

| Variante | F1 macro (prueba curada) | Pares de arreglos reales | AUC en alertas reales |
|---|---|---|---|
| Modelo completo | 0.8259 | 0.6321 | 0.6914 |
| Sin señales estáticas | 0.8087 | 0.6281 | 0.6943 |
| Sin código real | 0.8363 | 0.5244 | 0.4371 |

## 9. Validación externa

| Proyecto | Commit | Archivos | Candidatos | TP | FP | Dudosos | Sin revisar |
|---|---|---|---|---|---|---|---|
| spring-petclinic | 388d37d5d3cce226533390f700ccbfde332b4abe | 175 | 1 | 0 | 1 | 0 | 0 |
| crapi | b5fc307f3e5f875809b095b771108ef342a33724 | 424 | 84 | 24 | 54 | 6 | 0 |


Spring PetClinic es el control seguro; crAPI es el proyecto deliberadamente vulnerable. En crAPI la herramienta recupera debilidades reales (TLS sin verificar, SSRF y objetos sin control de acceso). La mayoría de sus falsos positivos son el mismo caso: un `fetch` del cliente web a su propio servicio. El detalle está en `docs/VALIDACION_EXTERNA.md`. El JSON incluye el hash del modelo; el informe advierte si no coincide.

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
- `API3:2023`: Soporte público suficiente, pero F1 de validación 0.13 y de prueba 0.12: el clasificador no distingue esta categoría con evidencia suficiente. Se excluye del modelo final y se declara no evaluada; requiere datos adicionales o validación contextual.
- **Falsos positivos/negativos:** las señales estáticas pueden localizar
  coincidencias léxicas sin contexto; la revisión manual es obligatoria.

## 11. Conclusiones

El modelo obtiene **0.8259 de F1 macro** en prueba y
**0.3664** de diferencia frente a la
línea base de reglas; la ablación sin variables estáticas y sin código real queda documentada
en `reports/ablation.json`. En código real de proyectos no vistos acierta bastante menos:
ordena bien **0.6321** de los pares de arreglos,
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
