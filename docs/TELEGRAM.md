# Notificaciones de seguridad por Telegram

El workflow independiente `Telegram Security Notification` escucha la finalización de `PR Pipeline`. Lee el artefacto `vulnminer-report` asociado a ese run y solo envía una alerta cuando `result.status` es `blocked` o `error`. Los reportes `approved` no generan mensajes.

## Bot y grupo

- Bot creado: **DevSecOps ESPE Security Bot** (`@ESPE_Security_Bot`).
- Grupo: **DevSecOps ESPE - Alertas de Seguridad**.
- El identificador del grupo se almacena exclusivamente en el secreto `TELEGRAM_CHAT_ID` del entorno `telegram` (no se publica en el código ni en la documentación).
- El bot está agregado al grupo sin permisos de administrador, limitado al envío de alertas.

## Variables y secretos

El workflow requiere `TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID`, almacenados únicamente en el GitHub Environment `telegram` (restringido a la rama `main`). No se conservan secretos duplicados a nivel de repositorio ni se copian valores al código, a archivos `.env` ni a los registros.

El notificador no necesita acceso a esos valores durante las pruebas locales.

## Funcionamiento y seguridad

El evento `workflow_run` escucha `PR Pipeline` completado. El job descarga el artefacto del identificador de ejecución que originó el evento. Hace checkout explícito de la rama predeterminada del repositorio para cargar el notificador; nunca hace checkout de la rama del PR ni ejecuta código descargado del PR. Los permisos se limitan a leer artefactos y código.

El texto contiene repositorio, usuario, commit, PR, ramas, microservicios, recuento, categorías, severidades, estado y enlace al run. Se envía como texto plano. El script selecciona campos individuales del reporte y no serializa hallazgos completos; `evidence.line_excerpt`, código, credenciales y el detalle interno del error no se incluyen.

El envío es un canal independiente. Ante una respuesta HTTP fallida, una excepción de red o configuración faltante, el script registra un `warning` genérico, no imprime el token y termina sin cambiar el resultado del pipeline original ni el bloqueo de seguridad. Esto permite validar E12.

## Pruebas locales

Desde la raíz del repositorio, con Python 3:

```bash
python3 -m unittest ci.tests.test_notify_telegram
```

Las pruebas consumen `ci/fixtures/analysis-*.json` y simulan la capa HTTP. No requieren credenciales, no acceden a la red y no envían mensajes reales. Comprueban `blocked`, `error`, `approved`, exclusión de `evidence.line_excerpt`, manejo de errores HTTP y ausencia del token en los logs.

## Validación remota

Una vez promovido el workflow a `main`, la integración remota se valida con los escenarios **E02** (PR bloqueado por VULNMINER), **E08** (fallo del modelo), **E10** (corrección sin nueva alerta) y **E12** (fallo de entrega registrado con `::warning::` sin alterar el bloqueo del merge).
