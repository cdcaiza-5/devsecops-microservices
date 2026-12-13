# Reportes de ejemplo de VULNMINER

Fijan la forma de `analysis.json` que produce `vulnminer scan` a partir de C1
(contrato 3 del plan), para que el notificador y la CLI avancen por separado.

| Archivo | `result.status` | Código de salida | Qué ejercita |
|---|---|---|---|
| `analysis-approved.json` | `approved` | 0 | Un hallazgo de severidad baja que no bloquea: no se notifica |
| `analysis-blocked.json` | `blocked` | 1 | Dos hallazgos bloqueantes en `users` y `orders` y uno bajo |
| `analysis-error.json` | `error` | 2 | El análisis falló: `findings` vacío y el motivo en `result.error` |

- El notificador (S3) se prueba contra estos archivos. Todo su contenido es
  dato no confiable, y `evidence.line_excerpt` nunca se envía a Telegram.
- Las pruebas de la CLI (C1) comprueban que el reporte real tiene al menos
  estos campos. Si el formato cambia, se actualizan aquí en el mismo PR.
- Los hallazgos vienen de un análisis real de SecureShop; el repositorio, el
  commit, el PR y el enlace a la ejecución son ficticios.
