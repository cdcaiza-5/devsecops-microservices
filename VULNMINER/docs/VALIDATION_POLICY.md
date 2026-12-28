# Política de validación

La tabla de cobertura distingue **reconocido**, **con datos** y **validado**. Los
lenguajes y frameworks no se presentan como equivalentes solo por estar
soportados por el scanner.

## Regla

Para cada lenguaje o framework, usando la partición de prueba persistida:

| Estado | Condición |
|---|---|
| `validated` | soporte de prueba ≥ 30 y límite inferior del IC bootstrap 95 % de F1 macro ≥ 0,50 |
| `low support` | soporte de prueba entre 10 y 29 |
| `insufficient performance` | soporte ≥ 30 pero el límite inferior del IC < 0,50 |
| `not validated` | soporte < 10, sin predicciones o sin datos etiquetados |

El intervalo se calcula con 1.000 remuestreos bootstrap de las filas de prueba
(semilla 42) en `scripts/train.py`. Es una estimación de estabilidad, no una
garantía de generalización.

## Reglas adicionales

- Los casos `synthetic` y los controlados de framework se usan solo en
  entrenamiento; no entran en la prueba independiente.
- Los lenguajes/frameworks con pocos casos se reportan, pero no se usan para
  afirmar calidad comparable a Java/Python.
- El estado sale solo de la prueba curada. El resultado sobre código real, mucho más bajo, se
  reporta aparte (`real_code_test` en `reports/assessment.json`): `validated` no significa que el
  modelo acierte igual en proyectos reales.
- La validación externa se reporta aparte y lleva el hash del modelo que la produjo.
  Si el hash no coincide, el informe la marca como obsoleta.
- No se mueven casos de entrenamiento a prueba para alcanzar el umbral.

## Dónde se ve

- `reports/coverage_languages.csv` y `reports/coverage_frameworks.csv`:
  `test_f1_macro`, `f1_ci95_low`, `f1_ci95_high`, `validation_status`.
- `docs/COVERAGE.md`.
- La sección de cobertura del informe técnico.
