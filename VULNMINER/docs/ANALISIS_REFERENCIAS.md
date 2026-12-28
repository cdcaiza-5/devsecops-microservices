# Revisión del material docente y brechas

## Documento oficial del laboratorio

El PDF solicita clasificación para OWASP Top 10:2025 y OWASP API Security 2023, SEMMA, al menos 500 ejemplos con 100 seguros, comparación de dos modelos, métricas por clase, modelo serializado, dos lenguajes, descubrimiento de microservicios y reportes JSON/HTML. Recomienda 70/15/15 y pide evidencia para cinco categorías OWASP y cuatro API; categoriza la salida como posible hallazgo sujeto a revisión. Se incorpora la cautela de que confianza no equivale a severidad y se mantiene la prohibición de LLM.

## Notebook Taller 01

Implementa clasificación binaria con TF-IDF de unigramas/bigramas y Regresión Logística, split estratificado 75/25, accuracy, precision/recall/F1, matriz de confusión, errores y explicabilidad LIME. Puede descargar el dataset de Kaggle, pero si solo existe una clase genera controles seguros/vulnerables sintéticos. La evaluación es de fragmentos y no separa por repositorio.

**Reutilizado:** baseline textual supervisado, tratamiento de tokenización de código, métricas con foco en recall vulnerable, análisis de falsos positivos/negativos y el concepto de explicación local.

**Ampliación:** el muestreo actual combina código de OWASP Benchmark con etiquetas/CWE, reserva train/validation/test y agrega información de procedencia; el clasificador considera caracteres y señales estáticas aprendidas y se integra en una CLI.

## Notebook Taller 02

Construye aproximadamente 800 filas desde plantillas para diez categorías OWASP Top 10:2021, con mutaciones simples, tokens y comentarios; usa TF-IDF (1,2), Regresión Logística y Random Forest de 300 árboles. Compara en un split aleatorio, elige por accuracy, produce matriz de confusión y explicaciones SHAP/LIME. No usa fragmentos de un conjunto real para esas categorías y su clasificación corresponde a OWASP 2021, no al estándar actual de este laboratorio.

**Reutilizado:** EDA por categoría, TF-IDF que conserva símbolos de código, comparación de clasificadores clásicos, confusión y análisis crítico de artefactos sintéticos.

**No trasladado como evidencia:** las plantillas OWASP 2021 ni sus métricas no son equivalentes a datos públicos, a API Security 2023 ni a OWASP 2025. No se duplicó el generador de 800 registros sintéticos.

## Dataset del docente

El CSV tiene 1.000 filas y cuatro columnas: fragmento, tipo, ubicación y tokens preprocesados. Sin embargo, se reduce a diez fragmentos exactos distintos; solo tiene etiquetas `SQLi`/`XSS`, 500 filas por etiqueta, y ninguna clase segura. Mantener las 1.000 filas duplicaría los mismos textos y sesgaría el modelo. La muestra unificada conserva una copia de cada fragmento con procedencia docente y los originales siguen intactos.

## Actividades docentes

La primera actividad espera evaluación manual y LIME para diez fragmentos; la segunda explora un clasificador OWASP 2021 sintético y LIME/SHAP. Esos objetivos didácticos se mantienen en el análisis crítico de limitaciones, pero el alcance del PDF oficial de este proyecto es una CLI SEMMA para versiones 2025/2023; por eso el entregable se centra en datos trazables, entrenamiento reproducible, análisis de microservicios y reportes.

## Brechas cerradas y brechas abiertas

- **Cerrada:** la demostración ya no es solo un fixture sintético. Se ejecutó la
  CLI sobre Spring PetClinic (control seguro) y OWASP crAPI (proyecto vulnerable);
  los resultados y la revisión manual están en `docs/VALIDACION_EXTERNA.md`.
- **Cerrada parcialmente:** API Security tiene 4 categorías evaluadas
  (API2, API7, API8, API10) con soporte público. API3 se excluyó por F1 cercano al
  azar (0,13 en validación, 0,12 en prueba), no por falta de datos.
- **Actualizada:** el corpus ya no es casi totalmente Java: 3.806 registros Java,
  3.468 Python, 1.209 TypeScript, 1.165 C, 826 Ruby, 820 JavaScript, 710 Go, 389 C++,
  26 Rust y otros lenguajes/configuraciones, más el código real de
  `data/real_code.csv`. La política de `docs/VALIDATION_POLICY.md` distingue
  `validated`, `low support` y `not validated`; TypeScript, Kotlin, Rust, Bash y
  Swift no alcanzan el umbral.
- **Abierta:** no se dispone del proyecto desconocido que entregará el docente; la
  validación externa pública es una aproximación, no una garantía sobre ese
  proyecto.
- **Abierta:** las relaciones CWE-OWASP son contextuales; la tabla usada es una
  orientación curada que debe revisarse con el docente antes de presentarla como
  mapeo definitivo.
- **Abierta:** categorías de diseño, negocio, inventario, autorización y monitoreo
  necesitan contexto, pruebas dinámicas y revisión humana; el análisis textual
  aislado no las confirma.
- **Mitigada:** la contribución del modelo frente a reglas está medida en
  `reports/ablation.md`; el modelo supera la línea base, pero las señales siguen
  produciendo falsos positivos en constantes y endpoints.
