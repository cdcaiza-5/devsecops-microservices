# Versión ampliada con pruebas unitarias

Se incluyen 1.000 archivos de prueba y 2.000 escenarios ejecutados satisfactoriamente. Consulte [tests/README.md](tests/README.md) para instrucciones, resultados y alcance. Las pruebas caracterizan el comportamiento actual, no certifican seguridad.

# Dataset sintético de fragmentos de seguridad OWASP

## Contenido

1.000 archivos fuente individuales. 500 casos OWASP Top 10:2025 y 500 casos OWASP API Security Top 10:2023. Cinco lenguajes, 200 fragmentos por lenguaje. 50 por categoría (10 por lenguaje en cada categoría). Los 100 grupos de patrones se materializan en cinco lenguajes y dos variantes de contexto/estructura. No son 1.000 mecanismos de vulnerabilidad independientes; varios grupos también se solapan entre estándares. La etiqueta es la intención didáctica del ejemplo, no un resultado comprobado de explotación o de SAST.

- `samples/`: código con nombres neutrales, sin etiquetas OWASP dentro de los archivos.
- `metadata/ground_truth.csv`: etiquetas esperadas, CWE orientativo, grupo de patrón, hash y ruta.
- `metadata/ground_truth.jsonl`: mismas etiquetas en formato JSON Lines.
- `metadata/dataset_with_code.jsonl`: etiquetas y código para experimentos con modelos.
- `metadata/summary.json`: distribución y controles efectuados.

## Referencias
- OWASP Top 10:2025 — https://top10.owasp.org/2025/
- OWASP API Security Top 10:2023 — https://api-security.owasp.org/editions/2023/en/0x11-t10/
- CWE — https://cwe.mitre.org/

## Uso y limitaciones

Material de laboratorio, no apto para producción. No contiene objetivos reales ni payloads de explotación. Los servicios `lab` son abstracciones locales no implementadas, que representan operaciones ficticias; los casos SSRF usan operaciones mock sin realizar conexiones. `db` es una conexión o un statement que debe suministrar un laboratorio local si se desea ejecutar los ejemplos. Los fragmentos Java que utilizan `Lab` necesitan esa interfaz o clase de soporte; algunos ejemplos TypeScript requieren tipos Node. No es una aplicación compilable de extremo a extremo. Los ejemplos `native` usan APIs nativas o llamadas SQL convencionales; `contextual` representa fallos de diseño, políticas, configuración o controles que requieren contexto o adaptación. En particular, la cadena de suministro e inventario API son casos de diseño/configuración ilustrados mediante código, no manifiestos con CVE verificadas. No se ha realizado análisis SAST/DAST/SCA ni revisión independiente de las etiquetas. No se incluyen ejemplos negativos (seguros); por tanto, no permite calcular por sí solo especificidad, tasa de falsos positivos ni precisión de clasificación binaria completa. Para experimentos ML, agrupar por `pattern_group` antes de dividir el corpus, y considerar también agrupación semántica entre estándares para reducir fuga de datos. Se recomienda no proporcionar `metadata/` al analizador durante la evaluación ciega.

## Distribución por categoría

| Categoría | Riesgo | Fragmentos |
|---|---|---:|
| A01:2025 | Broken Access Control | 50 |
| A02:2025 | Security Misconfiguration | 50 |
| A03:2025 | Software Supply Chain Failures | 50 |
| A04:2025 | Cryptographic Failures | 50 |
| A05:2025 | Injection | 50 |
| A06:2025 | Insecure Design | 50 |
| A07:2025 | Authentication Failures | 50 |
| A08:2025 | Software or Data Integrity Failures | 50 |
| A09:2025 | Security Logging and Alerting Failures | 50 |
| A10:2025 | Mishandling of Exceptional Conditions | 50 |
| API1:2023 | Broken Object Level Authorization | 50 |
| API2:2023 | Broken Authentication | 50 |
| API3:2023 | Broken Object Property Level Authorization | 50 |
| API4:2023 | Unrestricted Resource Consumption | 50 |
| API5:2023 | Broken Function Level Authorization | 50 |
| API6:2023 | Unrestricted Access to Sensitive Business Flows | 50 |
| API7:2023 | Server Side Request Forgery | 50 |
| API8:2023 | Security Misconfiguration | 50 |
| API9:2023 | Improper Inventory Management | 50 |
| API10:2023 | Unsafe Consumption of APIs | 50 |
