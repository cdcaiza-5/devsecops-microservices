# SEMMA: ejecución, ajuste de hiperparámetros y resultados

Ejecución sobre el corpus ampliado (`data/vulnerabilities.csv`, **11.598 registros**)
y la partición persistida en `data/splits.csv`. Artefactos completos en `reports/`;
cobertura y estados de validación en `docs/COVERAGE.md` y
`docs/VALIDATION_POLICY.md`.

## 1. Sample

El corpus parte de OWASP Benchmark Java 1.2, OWASP Benchmark Python 0.1, el corpus
público de pruebas de Semgrep Community Rules (sin ejecutar el motor Semgrep), 10
muestras del docente y 9 pares de configuración. Después se amplió con:

- **2.307 filas** de Semgrep (nuevos lenguajes y frameworks) y **6 casos
  controlados** de Next.js/FastAPI.
- **1.554 funciones** del Juliet Test Suite 1.3 (C y C++), licencia CC0.
- **26 filas Rust** del corpus Semgrep.
- **7 casos públicos** de FastAPI/Next.js (SSTI, autorización y versiones
  vulnerables de Next.js).
- **699 fragmentos** de proyectos open source corrientes, asumidos seguros y solo para
  entrenamiento (`docs/FUENTES.md`, sección 9).
- La depuración descartó 178 + 44 filas ambiguas o duplicadas.

Resultado:

- **11.598 registros**: 5.749 vulnerables y 5.849 seguros; 0 códigos duplicados.
- **Partición:** 8.399 train / 1.665 val / 1.534 test. El train incluye 7.675
  públicos, 25 filas docente/sintéticas y 699 asumidas seguras; no hay códigos
  compartidos.
- La partición se genera con `scripts/clean_dataset.py`/los scripts de ampliación
  y se persiste en `data/splits.csv`.

## 2. Explore

`scripts/explore.py` produce `exploration.json`, `descriptive_stats.csv`,
`split_distribution.csv`, `framework_distribution.csv` y gráficos de etiquetas,
lenguajes, frameworks, soporte OWASP, señales, desbalance, longitud y partición.

Lenguajes: Java 3.545; Python 2.975; C 1.165; JavaScript 766; Ruby 636; Go 510;
C++ 389; TypeScript 343; PHP 290; Terraform 280; Configuration 266; C# 202; Scala
120; Kotlin 47; Bash 32; Rust 26; Swift 6.

Frameworks inferidos: Java Servlet, Python Web, C, Python, JavaScript, Java, Go,
C++, Rails, Ruby, Terraform, Django, Flask, Express, C#, Spring Boot, Scala,
Pyramid, Kotlin, Laravel, TypeScript, Bash, Rust, FastAPI, Angular, Next.js y
Swift.

El desbalance por categoría es fuerte: A05 tiene 2.297 casos públicos y A10 solo
3; API8 288 y API1/API5 9/7. Los lenguajes nuevos tienen soporte desigual; la
política de validación evita presentarlos como equivalentes a Java/Python.

## 3. Modify

`src/vulnminer/features.py` combina TF-IDF de palabras (1–2 gramos, 60.000
features), TF-IDF de caracteres (3–5 gramos, 50.000) y 24 variables numéricas (22
señales estáticas + `line_count` + `has_http_endpoint`). El desbalance se trata
con `class_weight="balanced"` (`balanced_subsample` en Random Forest).

## 4. Model

38 pruebas de validación: 16 binarias, 11 OWASP y 11 API. Selección por F1 macro
en validación, desempate por recall vulnerable o F1 micro.

| Tarea | Ganador | Hiperparámetros | Umbral | Validación |
|---|---|---|---:|---:|
| Binario | SVM lineal calibrado | `C=2.0`, `class_weight=balanced` | 0,55 | F1 macro 0,8478 |
| OWASP 2025 | OvR SVM lineal calibrado | `C=0.5`, `class_weight=balanced` | 0,30 | macro activo 0,8409 |
| API 2023 | OvR regresión logística | `C=4.0`, `class_weight=balanced` | 0,45 | macro activo 0,7677 |

La calibración del SVM mezcla los pliegues con semilla fija. El corpus está ordenado por
fuente: sin mezclar, las filas nuevas caían todas en un pliegue y el F1 de validación
bajaba de 0,85 a 0,59.

El **umbral de archivo completo** (0,77) es el más bajo que mantiene los falsos positivos
de validación en 5 % o menos.

El bundle incluye pipelines, clases, umbrales, hashes del dataset/partición, seed,
versión de scikit-learn y estados de categorías. **API3:2023** se declara `no
evaluada` por F1 cercano al azar; las categorías con poco soporte también.

## 5. Assess

### Clasificación binaria (prueba independiente, 1.534 registros)

| Partición | Registros | Accuracy | Precision macro | Recall macro | F1 macro | Recall vulnerable |
|---|---:|---:|---:|---:|---:|---:|
| Entrenamiento público | 7.675 | 0,9890 | — | — | 0,9889 | — |
| Validación | 1.665 | 0,8486 | — | — | 0,8478 | — |
| **Prueba** | **1.534** | **0,8853** | **0,8845** | **0,8848** | **0,8847** | **0,8908** |

Matriz de confusión `[safe, vuln]`: `[[624, 86], [90, 734]]`; 176 errores
(86 falsos positivos y 90 falsos negativos).

### Escáner completo

`scripts/end_to_end.py` mide lo que decide un PR, no solo el modelo:

| Misma partición de prueba | Antes | Ahora |
|---|---:|---:|
| Vulnerables señalados | 18,4 % | 72,2 % |
| Vulnerables que bloquean | 16,5 % | 22,8 % |
| Seguros señalados | 5,6 % | 13,0 % |
| Seguros que bloquean | 5,6 % | 10,4 % |

Antes, el modelo solo veía las líneas con una señal estática, y 671 de los 824 casos
vulnerables no tienen ninguna. Buena parte de los seguros que ahora bloquean son casos de
OWASP Benchmark que sí concatenan una variable en el SQL, aunque su valor sea constante.

### Controles ausentes

El modelo no distingue una función que comprueba al dueño de otra que no lo hace: el código
es casi igual. Con 34 pares del mismo código con y sin la comprobación
(`tests/fixtures/missing_checks`), señalaba 6 versiones vulnerables y 6 seguras. Las reglas
de `controls.py` y otras seis de `rules.py` cubren parte de ese hueco:

| Medida | Antes | Ahora |
|---|---:|---:|
| Pares: versiones vulnerables señaladas (de 34) | 6 | 22 |
| Pares: versiones vulnerables que bloquean (de 34) | 1 | 18 |
| Pares: versiones seguras señaladas (de 34) | 6 | 6 |
| Pares: versiones seguras que bloquean (de 34) | 0 | 0 |
| Muestras del Ing. Cudco señaladas (de 1.000) | 190 | 515 |
| Muestras del Ing. Cudco que bloquean (de 1.000) | 122 | 382 |
| Seguros señalados en la partición de prueba | 13,0 % | 13,0 % |

Las 6 versiones seguras las señala el modelo, no las reglas, y son avisos bajos. Las reglas
se escribieron después de ver las muestras del Ing. Cudco, y los pares son propios: ambas
cifras son optimistas. La medida independiente está en `docs/VALIDACION_EXTERNA.md`.

También se probó entrenar con los pares y se descartó. Al ocultar un escenario completo, el
modelo señalaba como archivo completo hasta el 40 % de sus versiones seguras, y el F1 de
validación apenas cambiaba (0,850 a 0,857 como máximo). Los pares quedan solo como prueba de
regresión.

### Multietiqueta en prueba

- **OWASP Top 10:2025 (6 evaluadas):** F1 micro 0,9104; F1 macro activo 0,8586;
  exact match 0,8835. A01 0,8291; A02 0,8000; A04 0,9486; A05 0,9478; A07 0,8723;
  A08 0,7541. `no evaluada`: A03, A06, A09, A10.
- **OWASP API Security 2023 (4 evaluadas):** F1 micro 0,8261; F1 macro activo
  0,7555; exact match 0,9539. API2 0,8936; API7 0,5806; API8 0,8810; API10 0,6667.
  `no evaluada`: API1, API3, API4, API5, API6, API9.

### Cobertura validada

Con la política `docs/VALIDATION_POLICY.md` (test ≥ 30 y límite inferior del IC
bootstrap ≥ 0,50):

| Lenguaje | Test | F1 | IC 95 % inf. | Estado |
|---|---:|---:|---:|---|
| Java | 497 | 0,9577 | 0,9396 | validated |
| Python | 406 | 0,8545 | 0,8177 | validated |
| C | 173 | 0,9809 | 0,9564 | validated |
| JavaScript | 105 | 0,7199 | 0,6323 | validated |
| Ruby | 86 | 0,7669 | 0,6700 | validated |
| Go | 70 | 0,7486 | 0,6098 | validated |
| C++ | 54 | 1,0000 | 1,0000 | validated |
| PHP | 36 | 0,7500 | 0,5669 | validated |
| Terraform | 41 | 0,7230 | 0,4605 | insufficient performance |
| Configuration | 30 | 0,5928 | 0,4000 | insufficient performance |
| C# | 17 | 0,7167 | 0,4138 | low support |
| Scala | 12 | 0,6571 | 0,3333 | low support |
| TypeScript | 3 | 0,2500 | 0,0000 | not validated |
| Kotlin | 3 | 0,6667 | 0,0000 | not validated |
| Rust | 1 | 1,0000 | 0,0000 | not validated |
| Bash/Swift | 0 | — | — | not validated |

C/C++ salen de Juliet, con plantillas muy regulares y familias de CWE compartidas;
su F1 alto no demuestra generalización a proyectos C/C++ reales. La tabla completa
y los frameworks están en `docs/COVERAGE.md`.

### Errores, ablación y validación externa

`reports/error_analysis.md` resume los 176 errores por lenguaje, procedencia y CWE.
`reports/ablation.md` compara con la línea base de señales + CWE:

- Binario: modelo 0,8847 vs señales 0,4595 (**+0,4252** de F1 macro).
- OWASP: modelo 0,9104 vs señales 0,3080 (**+0,6024** de F1 micro).
- API: modelo 0,8261 vs señales 0,4267 (**+0,3994** de F1 micro).
- Sin las 24 variables estáticas: F1 binario 0,8385 (**−0,0461**).

La validación externa actual (`docs/VALIDACION_EXTERNA.md`) es: Spring PetClinic
(5 candidatos: 2 FP y 3 avisos sin revisar) y crAPI (85 candidatos; 18 revisados: 13 TP,
3 FP y 2 dudosos). El JSON lleva el hash del modelo. La demostración mantiene 5
servicios, 14 archivos, 13 candidatos y 6 categorías OWASP + 4 API.
