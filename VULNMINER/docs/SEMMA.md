# SEMMA: ejecución, ajuste de hiperparámetros y resultados

Ejecución sobre el corpus curado (`data/vulnerabilities.csv`, **14.085 registros**), el
código real (`data/real_code.csv`, **33.007 fragmentos**) y sus particiones
persistidas. Artefactos completos en `reports/`; cobertura y estados de validación en
`docs/COVERAGE.md` y `docs/VALIDATION_POLICY.md`.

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
- **3.186 fragmentos** de 18 proyectos open source corrientes, asumidos seguros y solo
  para entrenamiento (`docs/FUENTES.md`, sección 9).
- La depuración descartó 178 + 44 filas ambiguas o duplicadas.

Resultado:

- **14.085 registros**: 5.749 vulnerables y 8.336 seguros; 0 códigos duplicados.
- **Partición:** 10.886 train / 1.665 val / 1.534 test. El train incluye 7.675
  públicos, 25 filas docente/sintéticas y 3.186 asumidas seguras; no hay códigos
  compartidos.
- La partición se genera con `scripts/clean_dataset.py`/los scripts de ampliación
  y se persiste en `data/splits.csv`.

### Código real

Los fragmentos curados son cortos y regulares, distintos de los de un PR. `data/real_code.csv`
añade código de 3.588 proyectos reales: 10.241 cambios de seguridad, cada uno antes y después
del arreglo, y 12.525 alertas de análisis marcadas como reales o falsas alarmas. La partición es
por proyecto: 20.272 train / 4.429 val / 8.306 test. Ningún proyecto de prueba aparece en el
entrenamiento, así que mide si lo aprendido sirve en proyectos nuevos.

## 2. Explore

`scripts/explore.py` produce `exploration.json`, `descriptive_stats.csv`,
`split_distribution.csv`, `framework_distribution.csv` y gráficos de etiquetas,
lenguajes, frameworks, soporte OWASP, señales, desbalance, longitud y partición.

Lenguajes: Java 3.806; Python 3.468; TypeScript 1.209; C 1.165; Ruby 826; JavaScript 820;
Go 710; PHP 519; C# 396; C++ 389; Terraform 280; Configuration 266; Scala 120; Kotlin 47;
Bash 32; Rust 26; Swift 6.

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

Dos cambios evitan que el modelo aprenda atajos en lugar de código:

- **Comentarios:** se quitan antes de calcular las variables, al entrenar y al escanear.
- **Pistas de etiqueta:** la mitad de las filas curadas de entrenamiento delataba la respuesta en
  un nombre o un texto (`badSink`, `ok1`, `"safe"`). Se reemplazan por nombres neutros, solo en
  entrenamiento.

En las alertas de Semgrep hay unas trece falsas por cada real. Dentro de cada fuente, las reales y
las falsas pesan lo mismo.

## 4. Model

38 pruebas de validación: 16 binarias, 11 OWASP y 11 API. El modelo binario se elige por el
promedio de tres medidas de validación: F1 macro en el corpus curado, pares de arreglos reales
bien ordenados y AUC sobre alertas reales. Los de categorías, por F1 macro con desempate por F1
micro.

| Tarea | Ganador | Hiperparámetros | Validación |
|---|---|---|---|
| Binario | Regresión logística | `C=4.0` | promedio 0,7137: F1 0,7866, pares 0,6397, alertas 0,7148 |
| OWASP 2025 | OvR SVM lineal calibrado | `C=0.25`, umbral 0,35 | F1 macro activo 0,8307 |
| API 2023 | OvR SVM lineal calibrado | `C=0.5`, umbral 0,30 | F1 macro activo 0,7403 |

La calibración del SVM mezcla los pliegues con semilla fija. El corpus está ordenado por
fuente: sin mezclar, las filas añadidas al final caían todas en un pliegue. En la versión
anterior eso bajaba el F1 de validación de 0,85 a 0,59.

**Umbrales.** El escáner avisa desde 0,613 y bloquea desde 0,788. Son los puntajes que
solo superan el 5 % y el 1 % de los fragmentos corrientes, cada uno puntuado por un modelo
entrenado sin su proyecto. Un hallazgo sin categoría avisa, pero no bloquea.

El bundle incluye pipelines, clases, umbrales, hashes de los datos y la partición, seed,
versión de scikit-learn y estados de categorías. **API3:2023** se declara `no
evaluada` por F1 cercano al azar; las categorías con poco soporte también.

## 5. Assess

### Antes y después

«Antes» es la versión previa a este cambio, con el modelo entrenado solo con el corpus curado.
Las dos se miden sobre los mismos datos.

| Medida | Azar | Antes | Ahora |
|---|---:|---:|---:|
| Arreglos reales: puntúa más la versión vulnerable | 0,500 | 0,541 | **0,632** |
| Alertas de Semgrep: separa las reales (AUC) | 0,500 | 0,407 | **0,691** |
| Señales propias: separa las reales (AUC) | 0,500 | 0,523 | **0,590** |
| Prueba curada sin comentarios ni pistas (F1 macro) | 0,500 | 0,797 | **0,816** |
| Prueba curada tal como está (F1 macro) | 0,500 | **0,885** | 0,826 |

El F1 en la prueba curada baja porque sus filas todavía delatan la etiqueta y el modelo ya no
aprovecha esas pistas. En proyectos que no vio, el modelo anterior estaba casi al azar.

Los arreglos reales son 2.178 pares de 526 proyectos; el intervalo de 95 %, calculado por
proyecto, es 0,606 a 0,659. El de las alertas de Semgrep (250 reales y 3.425 falsas) es
0,611 a 0,771, y el de las señales propias (68 y 207), 0,412 a 0,755: con tan pocas,
no se puede afirmar que supere al azar.

### Clasificación binaria (prueba curada, 1.534 registros)

| Partición | Registros | Accuracy | Precision macro | Recall macro | F1 macro | Recall vulnerable |
|---|---:|---:|---:|---:|---:|---:|
| Entrenamiento público | 7.675 | 0,9130 | — | — | 0,9122 | — |
| Validación | 1.665 | 0,7880 | — | — | 0,7866 | — |
| **Prueba** | **1.534** | **0,8272** | **0,8269** | **0,8253** | **0,8259** | **0,8519** |

Matriz de confusión `[safe, vuln]`: `[[567, 143], [122, 702]]`; 265 errores
(143 falsos positivos y 122 falsos negativos).

### Escáner completo

`scripts/end_to_end.py` mide lo que decide un PR, no solo el modelo:

| Qué bloquea | Antes | Ahora |
|---|---:|---:|
| Vulnerables de la prueba curada | 22,8 % | 47,9 % |
| Seguros de la prueba curada | 10,4 % | 12,5 % |
| Versión vulnerable de un arreglo real | 3,4 % | 10,1 % |
| Versión ya arreglada | 2,6 % | 5,1 % |
| Muestras del Ing. Cudco (de 1.000, todas vulnerables) | 382 | 655 |
| Pares con y sin comprobación: versiones vulnerables (de 34) | 18 | 19 |
| Pares con y sin comprobación: versiones seguras (de 34) | 0 | 0 |

Contando también los avisos, señala el 74 % de los vulnerables y el 23 % de los seguros de la
prueba curada. Las falsas alarmas en proyectos corrientes están en `docs/VALIDACION_EXTERNA.md`.

En arreglos reales el escáner ve como mucho 7 líneas. Señala el 34 % de las versiones
vulnerables y el 22 % de las ya arregladas, y bloquea pocas: la revisión humana sigue siendo
necesaria.

### Controles ausentes

El modelo no distingue una función que comprueba al dueño de otra que no lo hace: el código
es casi igual. De los 34 pares del mismo código con y sin la comprobación
(`tests/fixtures/missing_checks`), el modelo solo señalaba 6 versiones vulnerables y 6 seguras.
Las reglas de `controls.py` y otras seis de `rules.py` cubren parte de ese hueco: junto con el
modelo actual señalan 27 vulnerables y 3 seguras.

Las reglas se escribieron después de ver las muestras del Ing. Cudco, y los pares son propios:
ambas cifras son optimistas. La medida independiente está en `docs/VALIDACION_EXTERNA.md`.

También se probó entrenar con los pares y se descartó. Al ocultar un escenario completo, el
modelo señalaba como archivo completo hasta el 40 % de sus versiones seguras. Los pares quedan
solo como prueba de regresión.

### Multietiqueta en prueba

- **OWASP Top 10:2025 (6 evaluadas):** F1 micro 0,9051; F1 macro activo 0,8608;
  exact match 0,8762. A01 0,84; A02 0,84; A04 0,92; A05 0,94; A07 0,86; A08 0,76. `no evaluada`: A03, A06, A09, A10.
- **OWASP API Security 2023 (4 evaluadas):** F1 micro 0,8333; F1 macro activo
  0,7645; exact match 0,9587. API10 0,50; API2 0,88; API7 0,80; API8 0,88.
  `no evaluada`: API1, API3, API4, API5, API6, API9.
- **En arreglos reales** la categoría es mucho menos fiable: F1 micro 0,62 en OWASP Top 10
  (A01 0,45; A02 0,02; A04 0,48; A05 0,74; A07 0,14; A08 0,49) y 0,17 en API Security
  (API10 0,26; API2 0,11; API7 0,23; API8 0,00).

### Cobertura validada

Con la política `docs/VALIDATION_POLICY.md` (test ≥ 30 y límite inferior del IC
bootstrap ≥ 0,50), sobre la prueba curada:

| Lenguaje | Test | F1 | IC 95 % inf. | Estado |
|---|---:|---:|---:|---|
| Java | 497 | 0,8950 | 0,8660 | validated |
| Python | 406 | 0,7918 | 0,7500 | validated |
| C | 173 | 0,9490 | 0,9071 | validated |
| JavaScript | 105 | 0,6081 | 0,5077 | validated |
| Ruby | 86 | 0,6742 | 0,5731 | validated |
| Go | 70 | 0,6064 | 0,4722 | insufficient performance |
| C++ | 54 | 1,0000 | 1,0000 | validated |
| Terraform | 41 | 0,5632 | 0,4225 | insufficient performance |
| PHP | 36 | 0,7243 | 0,5500 | validated |
| Configuration | 30 | 0,5694 | 0,3659 | insufficient performance |
| C# | 17 | 0,8583 | 0,6132 | low support |
| Scala | 12 | 0,7333 | 0,4126 | low support |
| TypeScript | 3 | 0,2500 | 0,0000 | not validated |
| Kotlin | 3 | 1,0000 | 1,0000 | not validated |
| Rust | 1 | 1,0000 | 0,0000 | not validated |
| Bash | 0 | — | — | not validated |
| Swift | 0 | — | — | not validated |

C/C++ salen de Juliet, con plantillas muy regulares y familias de CWE compartidas;
su F1 alto no demuestra generalización a proyectos C/C++ reales. La tabla completa
y los frameworks están en `docs/COVERAGE.md`.

### Errores y ablación

`reports/error_analysis.md` resume los 265 errores por lenguaje, procedencia y CWE.
`reports/ablation.md` compara con la línea base de señales + CWE:

- Binario: modelo 0,8259 vs señales 0,4595 (**+0,3664** de F1 macro).
- OWASP: modelo 0,9051 vs señales 0,3080 (**+0,5970** de F1 micro).
- API: modelo 0,8333 vs señales 0,4267 (**+0,4067** de F1 micro).

Y repite el entrenamiento final sin un ingrediente cada vez:

| Variante | F1 macro (prueba curada) | Pares de arreglos reales | AUC en alertas reales |
|---|---:|---:|---:|
| Modelo completo | 0,8259 | 0,6321 | 0,6914 |
| Sin señales estáticas | 0,8087 | 0,6281 | 0,6943 |
| Sin código real | 0,8363 | 0,5244 | 0,4371 |

La validación externa y la demostración están en `docs/VALIDACION_EXTERNA.md` y `docs/DEMO.md`.
