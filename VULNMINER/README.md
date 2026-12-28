# VULNMINER

Herramienta CLI académica que analiza proyectos de microservicios desde su
directorio raíz, identifica patrones asociados con posibles vulnerabilidades en
código y configuraciones, y clasifica los hallazgos según **OWASP Top 10:2025** y
**OWASP API Security Top 10:2023**. El componente central es un modelo de minería
de datos entrenado con la metodología **SEMMA**; no usa LLMs ni depende de un motor
SAST externo como mecanismo de clasificación.

Los hallazgos son **candidatos**: todos quedan en revisión manual, la confianza no
se interpreta como severidad y no se calcula CVSS.

## Instalación

Requiere Python 3.10 o superior.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -e .
```

`pip install -e .` permite que `vulnminer` cargue `models/vulnminer.joblib` desde el
repositorio. Si el modelo está en otra ruta:

```bash
export VULNMINER_MODEL=/ruta/vulnminer.joblib   # PowerShell: $env:VULNMINER_MODEL="..."
```

## Escaneo

Desde la raíz del proyecto que se desea analizar:

```bash
vulnminer scan . \
  --standards owasp2025,api2023 \
  --format json,html \
  --output ./reportes
```

También funciona con `python -m vulnminer scan . ...` si el paquete está instalado.
La CLI no reentrena: carga el bundle serializado.

El reporte JSON contiene los 13 campos obligatorios de cada hallazgo
(identificador, servicio, archivo, línea, problema, evidencia, categorías OWASP,
CWE, confianza, severidad y justificación, recomendación y estado). El HTML agrega
vistas por servicio, tabla de cobertura OWASP y categorías demostradas. Las
categorías sin soporte o con capacidad de detección insuficiente se declaran
`no evaluada`.

### Escaneo de cambios y pull requests

Para analizar solo los archivos modificados y generar un comentario de PR:

```bash
vulnminer scan . \
  --changed-only \
  --base-ref origin/dev \
  --format json,html,markdown \
  --output reports/pr \
  --fail-on-severity medium \
  --repository owner/repo \
  --commit "$(git rev-parse HEAD)" \
  --run-url https://github.com/owner/repo/actions/runs/1 \
  --author tu-usuario \
  --pr-number 123 \
  --pr-title "Mi cambio" \
  --source-branch feature/mi-cambio \
  --target-branch dev
```

Las opciones desde `--repository` hasta `--target-branch` solo se copian al reporte.
El código de salida indica si el PR puede continuar:

| Código | Significado | `result.status` |
|---:|---|---|
| 0 | Ningún hallazgo alcanza `--fail-on-severity` (por defecto `medium`) | `approved` |
| 1 | Hay hallazgos bloqueantes | `blocked` |
| 2 | El análisis no se completó: opción inválida, referencia Git inexistente o modelo ausente, vacío o dañado | `error` |

Cada hallazgo de `analysis.json` indica si bloquea (`blocking`), y `result` resume
`status`, `exit_code`, `blocking_findings`, `policy` y `error`. Con
`--fail-on-severity none` nunca se bloquea. Si el análisis falla, también se escribe
un reporte con `result.status = "error"`, el motivo y sin hallazgos. Si
`VULNMINER_MODEL` apunta a un archivo que no existe, el análisis falla en lugar de
buscar otro modelo.

`vulnminer scan` lee `.vulnminerignore` en la raíz analizada (sintaxis de
`.gitignore`: `#`, `!`, `dir/`, `/anclado`, `*`, `?` y `**`) y omite esas rutas en el
análisis completo y con `--changed-only`.

En este repositorio el job `vulnminer` del workflow `PR Pipeline` ejecuta este
análisis en cada PR, publica `analysis.md` en el resumen de la ejecución y guarda
los tres reportes en el artefacto `vulnminer-report`; el pipeline se describe en
[`../docs/PIPELINE.md`](../docs/PIPELINE.md).

## Dataset, entrenamiento y evaluación

El modelo aprende de dos conjuntos:

- **Corpus curado:** 14.085 registros (5.749 vulnerables, 8.336 seguros) en **17 lenguajes**
  (incluidos C, C++, Rust y Configuration) y frameworks inferidos; la partición está en
  [`data/splits.csv`](data/splits.csv).
- **Código real:** 33.007 fragmentos de 3.588 proyectos, sacados de arreglos de seguridad
  publicados y de alertas marcadas como reales o falsas
  ([`data/real_code.csv`](data/real_code.csv)). Se reparte por proyecto: ninguno de los de
  prueba aparece en el entrenamiento.

Las fuentes, la limpieza y las ampliaciones están en [`docs/FUENTES.md`](docs/FUENTES.md), y el
estado de validación en [`docs/COVERAGE.md`](docs/COVERAGE.md) y
[`docs/VALIDATION_POLICY.md`](docs/VALIDATION_POLICY.md).

```bash
# Opcional, solo si se reconstruye el dataset desde las fuentes:
# python scripts/clean_dataset.py
python scripts/explore.py
python scripts/train.py --jobs 4
python scripts/end_to_end.py --jobs 4
python scripts/analyze_errors.py
python scripts/ablation.py --retrain
python scripts/coverage_report.py
python scripts/plots.py
python scripts/build_report.py
python -m unittest discover -s tests -v
```

O todo el pipeline:

```bash
bash scripts/run_all.sh
```

El entrenamiento completo ejecuta 38 pruebas de validación y tarda unos **15 minutos** en un
equipo de 8 núcleos con `--jobs 4`. El número de trabajos no cambia el resultado; cada uno
usa cerca de 1,5 GB de memoria. En Google Colab siga
[`docs/COLAB.md`](docs/COLAB.md); no se necesita GPU.

### Resultados de la ejecución de referencia

| Tarea | Resultado en prueba |
|---|---|
| **Escáner completo** | Señala el 74 % de los casos vulnerables (bloquea el 48 %) y el 23 % de los seguros (bloquea el 13 %) |
| **Proyectos corrientes** | Bloquea el 0,5 % de los archivos de cuatro proyectos nuevos (antes, el 2,6 %) |
| **Arreglos reales** (azar: 50 %) | En el 63 % de los pares puntúa más la versión vulnerable (antes, el 54 %) |
| **Alertas reales** (azar: 0,5) | Las separa de las falsas con AUC 0,69 (antes, 0,41) |
| Clasificación binaria (solo el modelo) | Accuracy 0,8272 · F1 macro 0,8259 · recall vulnerable 0,8519 |
| OWASP Top 10:2025 | 6 categorías evaluadas · F1 micro 0,9051 · F1 macro activo 0,8608 |
| OWASP API Security 2023 | 4 categorías evaluadas · F1 micro 0,8333 · F1 macro activo 0,7645 |
| Ablación binaria | +0,3664 de F1 macro frente a la línea base de señales |
| Ablación sin código real | Los pares bien ordenados bajan del 63 % al 52 % |

Las filas en negrita son las que importan en un PR. Las demás miden el modelo sobre fragmentos
parecidos a los de entrenamiento, así que su resultado es más alto que en código nuevo. El
modelo anterior tenía más F1 en esa prueba (0,88), pero lo lograba en parte con nombres que
delatan la respuesta, y en proyectos reales estaba casi al azar.

Un hallazgo bloquea si el modelo pasa el umbral de bloqueo o si lo señala una regla directa de
severidad media o alta; el resto son avisos. En arreglos reales el escáner solo bloquea el
10 % de las versiones vulnerables, así que no sustituye la revisión humana. El detalle está en
[`docs/SEMMA.md`](docs/SEMMA.md) y [`reports/end_to_end.json`](reports/end_to_end.json).

También señala funciones que reciben un usuario, una credencial o una firma y no lo usan
(IDOR, login sin contraseña, webhook sin verificar). Qué cubre y qué no está en
[`docs/ARQUITECTURA.md`](docs/ARQUITECTURA.md#controles-ausentes).

`API3:2023` se declara `no evaluada` porque su F1 fue 0,13 en validación y 0,12 en
prueba; no se presenta una categoría cercana al azar. Los detalles están en
[`reports/assessment.json`](reports/assessment.json),
[`reports/owasp_metrics.csv`](reports/owasp_metrics.csv),
[`reports/error_analysis.md`](reports/error_analysis.md) y
[`reports/ablation.md`](reports/ablation.md).

La validación externa está en [`docs/VALIDACION_EXTERNA.md`](docs/VALIDACION_EXTERNA.md):
Spring PetClinic (control seguro) produjo un solo aviso, falso positivo, y no bloquea nada. En
OWASP crAPI (vulnerable a propósito) produjo 84 candidatos, todos revisados: 24 fallos reales, 54
falsas alarmas y 6 dudosos. 46 de las falsas alarmas son el mismo caso, un `fetch` del cliente
web a su propio servicio. El JSON lleva el hash del modelo. La herramienta es útil como triaje, no
como confirmación automática.

## Demostración

El fixture [`examples/demo-microservices`](examples/demo-microservices/README.md)
tiene cinco servicios (Node/Express, Python/FastAPI y Java/Spring Boot) y demuestra
6 categorías de OWASP Top 10:2025 y 4 de API Security 2023. El guion está en
[`docs/DEMO.md`](docs/DEMO.md).

## Estructura

```text
VULNMINER/
  data/                 dataset, particiones y licencias
  models/               modelo serializado
  scripts/              sample, explore, train, assess, extremo a extremo, ablación, reporte
  src/vulnminer/        CLI, scanner, reglas, features, catálogo, particiones
  reports/              métricas, gráficos, análisis y reportes de demo
  notebooks/            recorrido SEMMA ejecutado
  tests/                pruebas de integridad y funcionales
  docs/                 SEMMA, fuentes, diccionario, CWE-OWASP, demo, Colab, informe
```

## Documentación

- [`docs/SEMMA.md`](docs/SEMMA.md) — fases, hiperparámetros y resultados.
- [`docs/FUENTES.md`](docs/FUENTES.md) — fuentes, limpieza y partición.
- [`docs/DICCIONARIO.md`](docs/DICCIONARIO.md) — diccionario del dataset y particiones.
- [`docs/CWE_OWASP.md`](docs/CWE_OWASP.md) — correspondencias y política de categorías.
- [`docs/ARQUITECTURA.md`](docs/ARQUITECTURA.md) — arquitectura y flujo de análisis.
- [`docs/DEMO.md`](docs/DEMO.md) — guion de la demostración funcional.
- [`docs/VALIDACION_EXTERNA.md`](docs/VALIDACION_EXTERNA.md) — validación y errores.
- [`docs/COLAB.md`](docs/COLAB.md) — entrenamiento en Colab.
- [`docs/COVERAGE.md`](docs/COVERAGE.md) — lenguajes y frameworks reconocidos/validados.
- [`docs/VALIDATION_POLICY.md`](docs/VALIDATION_POLICY.md) — regla `validated`/`low support`/`not validated`.
- [`docs/INFORME_TECNICO.pdf`](docs/INFORME_TECNICO.pdf) — informe técnico compilado (PDF).
- [`docs/INFORME_TECNICO.md`](docs/INFORME_TECNICO.md) — informe consolidado.

## Pruebas

```bash
python -m unittest discover -s tests -v
```

Cubren catálogos, mínimos del dataset, integridad de la partición, cobertura de
categorías y lenguajes, evidencia/CWE, descubrimiento de servicios con Compose,
tecnologías, reglas directas, controles ausentes, entradas hostiles, umbrales de aviso y de
bloqueo, código real, campos obligatorios del reporte, escaneo de archivos cambiados,
Markdown de PR, nuevas fuentes C/C++/Rust/FastAPI/Next.js y la demostración 5 + 4.

## Límites

- Análisis textual por ventanas; no resuelve flujo de datos entre archivos o
  servicios.
- La falta de autorización solo se detecta si la función recibe al usuario y no lo usa. Lo
  que depende de middleware, lógica de negocio, inventario o monitoreo requiere revisión
  contextual o dinámica.
- TypeScript y Configuration tienen menos soporte de prueba que Java/Python.
- Las etiquetas del código real salen de los arreglos publicados, no de una revisión manual.
- La prueba curada comparte proyectos de origen con el entrenamiento; la generalización se mide
  con el código real de otros proyectos y con la validación externa.
- La severidad es una estimación didáctica por categoría; no es CVSS.
- El modelo se serializa con la versión de scikit-learn usada al entrenar. Si se
  mueve entre entornos, reentrene o fije la misma versión.
