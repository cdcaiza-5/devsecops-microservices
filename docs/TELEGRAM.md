# Informes de seguridad por Telegram

El workflow independiente `Telegram Security Notification` escucha la finalización
de `PR Pipeline`, descarga `vulnminer-report` del mismo `workflow_run` y usa el
`analysis.json` generado por VULNMINER. Solo publica mensajes para
`result.status=blocked` o `result.status=error`. `approved` no genera solicitudes a
Telegram.

## Contrato real del reporte VULNMINER

La auditoría se realizó sobre `VULNMINER/src/vulnminer/features.py`, `scanner.py`,
`catalog.py`, `policy.py`, la CLI, el modelo de salida y los resultados de
`VULNMINER/reports/demo-scan/analysis.json` y `ci/fixtures/analysis-*.json`.
El pipeline aplica la política al reporte de `scan`; por eso el artefacto añade
`repository`, `commit`, `run_url`, `result` y, en cada finding, `blocking`.

El reporte escaneado puede incluir:

| Sección | Campos reales |
|---|---|
| Ejecución | `tool`, `version`, `generated_at`, `project_root`, `project_name`, `repository`, `commit`, `run_url` |
| Pull Request | `pr.number`, `pr.author`, `pr.title`, `pr.source`, `pr.target` |
| Análisis | `standards`; `summary.microservices`, `summary.files_analyzed`, `summary.potential_findings`, `summary.categories_demonstrated` |
| Servicios | Cada entrada de `services`: `name`, `path`, `files`, `technologies` |
| Cobertura | `category_coverage` con `evaluated`, `not_evaluated` y `demonstrated` por estándar; `support_notice` |
| Modelo | `model_metadata`: modelos seleccionados e hiperparámetros, thresholds, versiones, hashes de dataset/partición, semilla y categorías excluidas |
| Hallazgo | `id`, `microservice`, `file`, `language`, `line`, `problem`, `cwe`, `evidence`, `owasp_top10_2025`, `owasp_api_2023`, `confidence`, `category_confidence`, `severity_estimate`, `severity_basis`, `recommendations`, `status`, `classification_basis`; la política añade `blocking` |
| Evidencia | `evidence.description`, `evidence.line_excerpt`, `evidence.cwe` |
| Categoría | `code`, `name`, `confidence` |
| Resultado | `result.status`, `exit_code`, `blocking_findings`, `policy`, `error` |

`line` es el número de línea real; VULNMINER no genera un objeto de ubicación
separado. `problem`, `evidence.description` y `classification_basis` son los
campos disponibles para entender el diagnóstico. `severity_basis` explica que la
severidad es didáctica y no CVSS. `recommendations` viene del catálogo de
mitigaciones de VULNMINER. Los informes de error no incluyen servicios ni findings;
por eso no se atribuye un microservicio cuando el reporte no puede determinarlo.

No aparecen campos independientes para impacto explotable, justificación
específica de negocio o una explicación libre del modelo. La notificación no los
inventa. La alerta aprovecha todos los campos de finding útiles disponibles. No
incluye `project_root` porque puede revelar rutas locales, ni muestra los
parámetros/hash del entrenamiento porque no orientan la corrección del PR. Sí
presenta `version`, estándares y cobertura del modelo cuando el reporte los trae.

## BLOCKED: diagnóstico accionable

El mensaje comunica el resultado y la ejecución; resume recuento de hallazgos,
bloqueantes, microservicios, severidades y categorías. Los findings se agrupan por
microservicio y se ordenan primero por severidad alta. Cada ficha muestra ID,
archivo/línea, lenguaje, problema, CWE, categorías OWASP con confianza de
categoría, confianza del modelo, severidad y su base, estado, base de
clasificación, descripción contextual y todas las recomendaciones. Un bloque
final resume recomendaciones repetidas sin sustituir las fichas individuales.

Ejemplo completo generado a partir de `ci/fixtures/analysis-blocked.json`; el
fragmento de línea que existe en el fixture se excluye:

```text
🚨 ALERTA DE SEGURIDAD — BLOCKED
Ejecución: 1000000001
Repositorio: cdcaiza-5/devsecops-microservices
Usuario GitHub: developer01
Commit: 3f9c2a7d1e8b4c6a9f0e2d5b7c1a3e8f6d4b2c9a
Pull Request: 7
Título: Filtro de usuarios por rol
Rama origen: feature/users-filter
Rama destino: dev
Pull Request: https://github.com/cdcaiza-5/devsecops-microservices/pull/7
GitHub Actions: https://github.com/cdcaiza-5/devsecops-microservices/actions/runs/1000000001

📋 RESUMEN EJECUTIVO
Analizador: VULNMINER 0.2.0
Generado: 2026-12-14T15:04:05+00:00
Estándares: api2023, owasp2025
Hallazgos potenciales: 3
Hallazgos bloqueantes: 2
Microservicios analizados: 2
Archivos analizados: 3
Microservicios afectados: orders, users
Distribución por severidad: high: 2; low: 1
Categoría: OWASP 2025 A05:2025 Injection — 2 hallazgo(s)

⛔ DECISIÓN DEL PIPELINE
Resultado: VULNMINER identificó hallazgos que incumplen la política severity >= medium (2 bloqueante(s)).
El Pull Request permanece bloqueado. Corrige los hallazgos y publica un nuevo commit para ejecutar otro análisis.

🧩 MICROSERVICIO: orders

🔎 Hallazgo 01A47DAF6A8E · HIGH · bloqueante
Servicio: orders
Archivo: order/src/main/java/ec/edu/espe/order/service/impl/OrderServiceImpl.java
Lenguaje: Java
Línea: 297
Problema detectado: Posible inyección de datos no confiables en consultas, comandos o plantillas.
CWE: CWE-89
Clasificación: OWASP Top 10:2025: A05:2025 Injection (69.55%)
Confianza del modelo: 57.88%
Confianza de categoría: 69.55%
Severidad estimada: high
Base de severidad: Estimación didáctica por categorías A05:2025; no es CVSS ni la probabilidad del modelo.
Estado del hallazgo: requires_manual_review
Base de clasificación: Modelo supervisado sobre ventana de contexto; evidencia estática y consistencia CWE-OWASP.
Evidencia contextual: Concatenación de datos no confiables en una operación SQL
Mitigación recomendada: Validar entradas y preferir consultas parametrizadas, codificación de salida y APIs seguras.

🧩 MICROSERVICIO: users

🔎 Hallazgo DB1F686212B1 · HIGH · bloqueante
Servicio: users
Archivo: ms-users-nestjs/src/users/users.service.ts
Lenguaje: TypeScript
Línea: 207
Problema detectado: Posible inyección de datos no confiables en consultas, comandos o plantillas.
CWE: CWE-89
Clasificación: OWASP Top 10:2025: A05:2025 Injection (82.40%)
Confianza del modelo: 63.77%
Confianza de categoría: 82.40%
Severidad estimada: high
Base de severidad: Estimación didáctica por categorías A05:2025; no es CVSS ni la probabilidad del modelo.
Estado del hallazgo: requires_manual_review
Base de clasificación: Modelo supervisado sobre ventana de contexto; evidencia estática y consistencia CWE-OWASP.
Evidencia contextual: Concatenación de datos no confiables en una operación SQL
Mitigación recomendada: Validar entradas y preferir consultas parametrizadas, codificación de salida y APIs seguras.

🔎 Hallazgo 8A8F90C302E6 · LOW · no bloqueante
Servicio: users
Archivo: ms-users-nestjs/scripts/healthcheck.mjs
Lenguaje: JavaScript
Línea: 23
Problema detectado: Ruta/archivo construido con datos variables
CWE: CWE-22
Confianza del modelo: 76.77%
Confianza de categoría: 0.00%
Severidad estimada: low
Base de severidad: Sin categoría OWASP asignada; severidad baja usada solo como marcador de revisión manual, no como estimación de impacto.
Estado del hallazgo: unclassified_review_required
Base de clasificación: Modelo supervisado sobre ventana de contexto; evidencia estática.
Evidencia contextual: Ruta/archivo construido con datos variables
Mitigación recomendada: Revisar manualmente el contexto del código y validar la ruta de datos.

🛠️ RESUMEN DE ACCIONES RECOMENDADAS
Revisar: Validar entradas y preferir consultas parametrizadas, codificación de salida y APIs seguras.
Revisar: Revisar manualmente el contexto del código y validar la ruta de datos.

Parte 1/1
```

## ERROR: diagnóstico del análisis

`ERROR` indica que VULNMINER no completó el análisis. No se comunica como una
detección de vulnerabilidades ni como evidencia de que no existan. Se incluye el
error de `result.error` solo después de saneamiento, el código de salida, la
política, la consecuencia sobre el PR y la URL para revisar los logs.

Ejemplo completo basado en `ci/fixtures/analysis-error.json`:

```text
🚨 ALERTA DE SEGURIDAD — ERROR
Ejecución: 1000000002
Repositorio: cdcaiza-5/devsecops-microservices
Usuario GitHub: developer01
Commit: 3f9c2a7d1e8b4c6a9f0e2d5b7c1a3e8f6d4b2c9a
Pull Request: 9
Título: Reentrenar el modelo
Rama origen: feature/model-refresh
Rama destino: dev
Pull Request: https://github.com/cdcaiza-5/devsecops-microservices/pull/9
GitHub Actions: https://github.com/cdcaiza-5/devsecops-microservices/actions/runs/1000000001

📋 RESUMEN EJECUTIVO
Analizador: VULNMINER 0.2.0
Generado: 2026-12-14T15:04:05+00:00
Estándares: api2023, owasp2025
VULNMINER no completó el análisis; el número y la clasificación de hallazgos no están disponibles.

⚠️ DIAGNÓSTICO DEL ANÁLISIS
VULNMINER no pudo completar el análisis. Este estado no significa que no existan vulnerabilidades ni que se hayan confirmado hallazgos.
Detalle técnico informado: No se pudo cargar el modelo VULNMINER/models/vulnminer.joblib: archivo vacío o dañado
Código de salida: 2
Política configurada: severity >= medium
Microservicio afectado: no determinable con el reporte de error.
La integración queda detenida porque el análisis no terminó. Consulta el log completo de GitHub Actions, corrige la causa y repite el análisis.

Parte 1/1
```

## División y formato

Se envía texto plano, sin `parse_mode`, para que caracteres como `<`, `&`, `*` o
backticks no rompan entidades de Telegram. Cada mensaje queda por debajo de 3900
unidades UTF-16 (el límite de Telegram es 4096). Si no cabe, el notificador parte
el contenido en límites de campo/párrafo, sin descartar hallazgos ni truncar
descripciones. Cada parte repite PR, commit, ejecución y enlaces, y lleva
`Parte n/N`. Un campo largo conserva todos sus fragmentos y marca la continuación.

## Lista permitida y controles de seguridad

El notificador compone el texto a partir de campos escalares explícitos. No
serializa ni reenvía el JSON completo.

- **Incluye cuando existen:** metadatos de PR y run, resúmenes, severidad, cobertura
  de categorías, servicios afectados, ruta relativa, línea, lenguaje, problema,
  CWE, nombres/códigos/confianza de categorías, confianza del modelo, estado,
  bases de severidad/clasificación, descripción de evidencia y recomendaciones.
- **Nunca lee para construir el mensaje:** `evidence.line_excerpt`; tampoco imprime
  fragmentos de código.
- **Omite:** `project_root`, metadatos de entrenamiento que no ayudan a corregir el
  cambio y cualquier campo desconocido del artefacto.
- Aplana saltos y controles de layout; redacta asignaciones de credenciales,
  bearer tokens, tokens comunes, claves privadas y direcciones de correo en los
  campos textuales permitidos. Telegram no recibe `parse_mode`.
- El workflow mantiene `workflow_run`, `PR Pipeline`, Environment `telegram`, los
  secretos `TELEGRAM_BOT_TOKEN`/`TELEGRAM_CHAT_ID`, descarga por `run-id`, acciones
  fijadas a SHA y permisos mínimos. Checkout usa la rama predeterminada; el
  notificador no hace checkout del código del PR ni ejecuta el artefacto.
- Errores HTTP, respuesta API rechazada, respuesta JSON inválida y fallos de red
  producen solo un `warning` sin imprimir token, chat ID ni cuerpo remoto. El
  proceso de notificación termina con código cero y no altera el resultado del
  workflow `PR Pipeline`.

## Secretos y configuración

`TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID` se consumen desde el GitHub Environment
`telegram`. El notificador no necesita credenciales durante las pruebas locales.
No se guardan valores secretos en código, fixtures, ejemplos ni logs.

El destino configurado es el grupo **DevSecOps ESPE - Alertas de Seguridad** y el
bot **@ESPE_Security_Bot**. El identificador del grupo solo se conserva como
secreto de Environment.

## Pruebas locales

Desde la raíz del repositorio:

```bash
python -m unittest ci.tests.test_notify_telegram -v
```

Las pruebas usan fixtures de VULNMINER (`ci/fixtures/analysis-*.json`) y el
resultado de escaneo incluido en `VULNMINER/reports/demo-scan/analysis.json`.
Simulan la capa HTTP; no usan credenciales reales, no acceden a Telegram y no
envían mensajes. Cubren campos ricos, agrupación, prioridad, conteos, cobertura,
ausencia de `line_excerpt`, redacción, campos opcionales, particionado, texto
Unicode, `blocked`, `error`, `approved`, fallos de red/API y preservación del
código de salida del pipeline.

## Validación remota

La prueba real se realiza desde GitHub Actions después de que el workflow esté en
la rama predeterminada y el Environment tenga sus secretos configurados. Los
escenarios E02 (`blocked`) y E08 (`error`) deben mostrar las partes de Telegram y
su recepción en el grupo. Un resultado `approved` debe completar el workflow sin
enviar mensaje. E12 valida el warning no fatal sin cambiar el resultado original.
