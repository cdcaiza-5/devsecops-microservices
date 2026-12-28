# Demostración funcional

La demostración usa el fixture multi-lenguaje de
[`examples/demo-microservices`](../examples/demo-microservices/README.md): cinco
servicios (Node.js/Express, Python/FastAPI y Java/Spring Boot), un
`docker-compose.yml` en la raíz y configuraciones de contenedor.

## Comando

```bash
cd examples/demo-microservices
vulnminer scan . \
  --standards owasp2025,api2023 \
  --format json,html \
  --output ./reportes
```

Si se ejecuta desde el repositorio sin instalar el paquete:

```bash
PYTHONPATH=../../src ../../.venv/bin/python -m vulnminer scan . \
  --standards owasp2025,api2023 --format json,html --output ./reportes
```

## Cobertura esperada

La demostración debe evidenciar al menos **5 categorías de OWASP Top 10:2025** y
**4 de OWASP API Security 2023**. El fixture está diseñado para producir:

| Archivo | Evidencia | OWASP 2025 | API 2023 | Bloquea |
|---|---|---|---|---|
| `api-gateway/src/proxy.js:3` | `fetch(req.query.target)` | A01 | API7 | sí |
| `product-service/Dockerfile:2` | `USER root` | — | API8 | sí |
| `order-service/app/main.py:8` | `requests.get(..., verify=False)` | A04 | API10 | sí |
| `product-service/src/main/java/com/example/LegacyDao.java:10` | concatenación SQL | A05 | — | sí |
| `auth-service/src/auth.js:5` | secreto JWT embebido | A07 | API2 | no |
| `user-service/app.py:18` | `pickle.loads` | A08 | — | sí |
| `user-service/app.py:5` | `DEBUG = True` | A02 | — | sí |

El secreto JWT queda como aviso: su puntaje (0,67) no llega al umbral de bloqueo (0,79).

Además, `api-gateway/src/proxy.js:9` (asignación masiva) queda como hallazgo
`unclassified_review_required`: el modelo no tiene evidencia suficiente para
asignarle una categoría y no se fuerza una etiqueta arbitraria.

El directorio raíz no se cuenta como microservicio: `docker-compose.yml` se usa
para mapear los contextos de build a sus nombres. La salida debe mostrar
`Microservicios identificados: 5` y `Archivos analizados: 14` (puede variar si se
añaden archivos al fixture).

## Guion de la demostración

1. Mostrar el árbol del fixture y explicar los cinco servicios y sus tecnologías.
2. Ejecutar el comando anterior.
3. Señalar el resumen: servicios, archivos, hallazgos y categorías demostradas.
4. Abrir `reportes/analysis.html` y recorrer:
   - tabla de microservicios y tecnologías,
   - cobertura OWASP con estado `evaluada`/`no evaluada` y hallazgos por categoría,
   - secciones por servicio con problema, CWE, severidad, estado, evidencia y recomendación.
5. Abrir `reportes/analysis.json` y mostrar los 13 campos obligatorios de un hallazgo.
6. Explicar que todos los hallazgos son potenciales; la confianza no es severidad.
7. Mostrar una categoría declarada `no evaluada` y explicar por qué (soporte o
   capacidad de detección insuficiente).

## Fallback

- Si el modelo no está en la ruta por defecto, usar `--model /ruta/vulnminer.joblib`
  o `VULNMINER_MODEL`.
- Si una categoría esperada no aparece después de reentrenar, no inventar la
  etiqueta: revisar la evidencia, ajustar el fixture y documentar la limitación.
- Si el escaneo falla por versión de scikit-learn, reentrenar con
  `python scripts/train.py` en el mismo entorno; el bundle guarda la versión usada.
- Guardar una copia de `reportes/` antes de la presentación por si el entorno
  de la demo falla.
