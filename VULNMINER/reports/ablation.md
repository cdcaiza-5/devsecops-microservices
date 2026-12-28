# Ablación: modelo frente a señales estáticas

Línea base: presencia de señales estáticas sobre el mismo fragmento, con las categorías derivadas de la tabla CWE–OWASP. El modelo usa la misma partición de prueba persistida; las métricas multietiqueta se calculan sobre filas vulnerables.

| Tarea | Método | F1 micro / macro | Recall / macro activo |
|---|---|---|---|
| Binario | Modelo | 0.8259 | 0.8519 |
| Binario | Señales | 0.4595 | 0.1857 |
| OWASP 2025 | Modelo | 0.9051 | 0.8608 |
| OWASP 2025 | Señales | 0.3080 | 0.3303 |
| API 2023 | Modelo | 0.8333 | 0.7645 |
| API 2023 | Señales | 0.4267 | 0.2356 |

## Interpretación

En binario, el modelo aporta +0.3664 de F1 macro y +0.6663 de recall vulnerable frente a la línea base. En multietiqueta, la comparación debe leerse por categoría: las señales aciertan las categorías mapeadas desde el CWE, mientras que el modelo puede recuperar patrones que la tabla no cubre y cometer errores propios. Un delta positivo no demuestra por sí solo generalización; por eso se complementa con la validación externa.

## Qué aporta cada ingrediente

Mismo algoritmo e hiperparámetros, reentrenado sin un ingrediente cada vez. En código real, 0,5 equivale al azar.

| Variante | F1 macro (prueba curada) | Pares de arreglos reales | AUC en alertas reales |
|---|---|---|---|
| Modelo completo | 0.8259 | 0.6321 | 0.6914 |
| Sin señales estáticas | 0.8087 | 0.6281 | 0.6943 |
| Sin código real | 0.8363 | 0.5244 | 0.4371 |

Los valores completos y las métricas por categoría están en `reports/ablation.json`.
