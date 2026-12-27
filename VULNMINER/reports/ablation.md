# Ablación: modelo frente a señales estáticas

Línea base: presencia de señales estáticas sobre el mismo fragmento, con las categorías derivadas de la tabla CWE–OWASP. El modelo usa la misma partición de prueba persistida; las métricas multietiqueta se calculan sobre filas vulnerables.

| Tarea | Método | F1 micro / macro | Recall / macro activo |
|---|---|---|---|
| Binario | Modelo | 0.8847 | 0.8908 |
| Binario | Señales | 0.4595 | 0.1857 |
| OWASP 2025 | Modelo | 0.9104 | 0.8586 |
| OWASP 2025 | Señales | 0.3080 | 0.3303 |
| API 2023 | Modelo | 0.8261 | 0.7555 |
| API 2023 | Señales | 0.4267 | 0.2356 |

## Interpretación

En binario, el modelo aporta +0.4252 de F1 macro y +0.7051 de recall vulnerable frente a la línea base. En multietiqueta, la comparación debe leerse por categoría: las señales aciertan las categorías mapeadas desde el CWE, mientras que el modelo puede recuperar patrones que la tabla no cubre y cometer errores propios. Un delta positivo no demuestra por sí solo generalización; por eso se complementa con la validación externa.

Los valores completos y las métricas por categoría están en `reports/ablation.json`.
