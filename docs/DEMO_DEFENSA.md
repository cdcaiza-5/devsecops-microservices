# Guion de defensa del pipeline DevSecOps

## Preparación común

1. Usar un clon del repositorio, Docker Compose v2, Node.js 24, Java 21, Python 3.12 y GitHub CLI si se consultarán runs desde terminal.
2. Confirmar las ramas remotas con `git fetch origin --prune` y `git branch -avv`. No usar `--force` ni enviar commits directamente a `dev`, `test` o `main`, salvo el intento controlado de rechazo de E11.
3. Configurar `.env` local a partir de `.env.example`, generar certificados con `make certs`, levantar el stack con `make up` y cargar cuentas/datos con `node scripts/seed.mjs`.
4. La contraseña de demostración es la del seed documentado (`ClaveSegura2026!`) o `SEED_PASSWORD`; no se debe copiar a comandos que queden en el historial compartido.
5. Capturar PR, ejecución de `PR Pipeline`, checks, reporte `vulnminer-report` y estado de merge. No capturar tokens, claves privadas ni datos personales.
6. Antes de integrar una rama de demo, confirmar su diferencia contra la base. Los escenarios negativos se dejan sin merge.

Los comandos para crear un PR indican la rama que se debe elegir en la interfaz de GitHub. Este runbook no crea PR ni hace merges automáticamente. Para escenarios ya evidenciados, se indican los runs existentes.

---

## E01 — feature → dev sin vulnerabilidades

1. **Objetivo:** mostrar un PR válido que VULNMINER aprueba y cuyo `merge-gate` habilita.
2. **Preparación:** partir de `origin/dev`; escoger un cambio inocuo y pequeño.
3. **Origen / destino:** `feature/demo-e01-clean` → `dev`.
4. **Comandos Git:**

   ```bash
   git fetch origin
   git switch -c feature/demo-e01-clean origin/dev
   # aplicar un cambio inocuo revisado
   git add <archivo>
   git commit -m "docs(demo): prepare clean E01 change"
   git push -u origin feature/demo-e01-clean
   ```

5. **Ejecución:** abrir manualmente el PR hacia `dev`; esperar los checks obligatorios.
6. **Esperado:** `branch-policy`, build, VULNMINER, análisis de secretos, unitarias, integración y `merge-gate` exitosos; análisis `approved`.
7. **Evidencias:** diff pequeño, PR, resumen de VULNMINER, checks verdes y run.
8. **Limpieza:** cerrar el PR sin merge si era solo ensayo; eliminar la rama local y, si se publicó, la remota.

Hay una ejecución histórica de E01 en [la ficha E01](evidencias/escenarios/E01.md), con PR #12 y resultado aprobado.

## E02 — feature → dev con vulnerabilidades bloqueantes

1. **Objetivo:** demostrar que un hallazgo de severidad bloqueante impide integrar el PR y activa la alerta si Telegram está configurado.
2. **Preparación:** usar la rama local preparada `feature/demo-e02-blocked`, creada desde `origin/dev`; contiene un ejemplo aislado de interpolación SQL insegura en `ci/demo/e02_vulnerable.py`.
3. **Origen / destino:** `feature/demo-e02-blocked` → `dev`.
4. **Comandos Git:**

   ```bash
   git switch feature/demo-e02-blocked
   git show --stat --oneline HEAD
   git push -u origin feature/demo-e02-blocked
   ```

5. **Ejecución:** crear manualmente el PR hacia `dev` y esperar `vulnminer` y `merge-gate`.
6. **Esperado:** si el modelo clasifica el ejemplo como bloqueante, `result.status` será `blocked`, el check VULNMINER fallará y el merge quedará bloqueado. Telegram enviará una notificación únicamente después de que Carlos termine la configuración del Environment. Revisar el análisis real: no se presupone el resultado hasta ejecutar Actions.
7. **Evidencias:** PR/run, JSON del artefacto, check `vulnminer`, `merge-gate` y, cuando esté configurado, mensaje recibido sin `line_excerpt`.
8. **Limpieza:** no hacer merge; cerrar PR y eliminar la rama local y la remota publicada después de guardar evidencia.

## E03 — feature → test

1. **Objetivo:** probar que una feature no puede saltar directamente a `test`.
2. **Preparación:** existe `feature/e03-feature-a-test` local, siguiendo la rama remota con evidencia.
3. **Origen / destino:** `feature/e03-feature-a-test` → `test`.
4. **Comandos Git:**

   ```bash
   git switch feature/e03-feature-a-test
   git log -1 --oneline
   git push -u origin feature/e03-feature-a-test
   ```

5. **Ejecución:** si se repite, abrir el PR manualmente con destino `test`. El PR histórico ya documentado no necesita repetirse.
6. **Esperado:** `branch-policy` rechaza el flujo; los demás controles se omiten y `merge-gate` falla.
7. **Evidencias:** salida de `branch-policy`, checks omitidos y estado bloqueado.
8. **Limpieza:** cerrar el PR sin merge; conservar la rama remota histórica si sirve de evidencia. No eliminar trabajo ajeno.

La validación completada está en [la ficha E03](evidencias/escenarios/E03.md), PR #13.

## E04 — feature → main

1. **Objetivo:** demostrar que una feature tampoco puede saltar `dev` y `test` para llegar a `main`.
2. **Preparación:** usar una rama desechable `feature/demo-e04-feature-to-main` desde `origin/dev`, o revisar la evidencia existente.
3. **Origen / destino:** `feature/demo-e04-feature-to-main` → `main`.
4. **Comandos Git:**

   ```bash
   git fetch origin
   git switch -c feature/demo-e04-feature-to-main origin/dev
   git commit --allow-empty -m "demo(e04): attempt feature to main"
   git push -u origin feature/demo-e04-feature-to-main
   ```

5. **Ejecución:** abrir el PR manualmente hacia `main`.
6. **Esperado:** `branch-policy` y `merge-gate` fallan; no se permite saltar etapas.
7. **Evidencias:** regla rechazada, checks y estado del PR.
8. **Limpieza:** cerrar sin merge y eliminar la rama descartable una vez guardadas las pruebas.

La ejecución histórica está en [la ficha E04](evidencias/escenarios/E04.md), PR #14.

## E05 — dev → main

1. **Objetivo:** demostrar que `main` solo recibe promociones desde `test`.
2. **Preparación:** `dev` local sigue a `origin/dev`; no contiene cambios propios. Hay evidencia real del intento anterior.
3. **Origen / destino:** `dev` → `main`.
4. **Comandos Git:**

   ```bash
   git fetch origin
   git switch dev
   git status --short --branch
   git log -1 --oneline origin/dev
   ```

5. **Ejecución:** revisar el PR histórico o, si Carlos decide repetirlo, crear manualmente un PR desde `dev` hacia `main`. No publicar cambios a `dev` desde esta demostración.
6. **Esperado:** `branch-policy` y `merge-gate` fallan porque `main` solo acepta `test`.
7. **Evidencias:** PR, mensaje exacto de branch policy y estado bloqueado.
8. **Limpieza:** cerrar sin merge; volver a la rama de trabajo. No eliminar ni cambiar `dev` o `main`.

La ejecución existente es [la ficha E05](evidencias/escenarios/E05.md), PR #15.

## E06 — dev → test con controles exitosos

1. **Objetivo:** demostrar la promoción válida desde desarrollo a pruebas.
2. **Preparación:** un cambio inocuo ya integrado legítimamente en `dev`; los controles locales de suites y seguridad deben estar disponibles.
3. **Origen / destino:** `dev` → `test`.
4. **Comandos Git:**

   ```bash
   git fetch origin
   git log -1 --oneline origin/dev
   git log -1 --oneline origin/test
   ```

5. **Ejecución:** crear manualmente un PR `dev` → `test`, revisar el diff y esperar controles de build, VULNMINER, secretos, pruebas unitarias, integración, funcionales, API y autorización.
6. **Esperado:** `branch-policy` permite el flujo y `merge-gate` solo pasa si todos los controles requeridos de `test` terminan correctamente.
7. **Evidencias:** PR, ocho checks requeridos, reporte aprobado y resultado del gate.
8. **Limpieza:** integrar solo según el proceso de revisión del repositorio; luego registrar el run post-merge. No hacer merge desde este guion.

## E07 — test → main con controles exitosos

1. **Objetivo:** demostrar la promoción válida a producción después de la etapa `test`.
2. **Preparación:** cambios revisados e integrados en `test`, con el pipeline de la etapa completado.
3. **Origen / destino:** `test` → `main`.
4. **Comandos Git:**

   ```bash
   git fetch origin
   git log -1 --oneline origin/test
   git log -1 --oneline origin/main
   ```

5. **Ejecución:** abrir manualmente el PR `test` → `main`; revisar además `final-security` y las reglas de protección.
6. **Esperado:** `branch-policy` permite el flujo, todos los controles de `main` terminan en éxito y `merge-gate` habilita la integración.
7. **Evidencias:** revisión, checks, análisis, verificación de protección y release posterior si se integra.
8. **Limpieza:** integrar solo con aprobación humana; no cambiar reglas ni hacer merge como parte de esta preparación.

## E08 — fallo del modelo

1. **Objetivo:** demostrar el cierre preventivo cuando VULNMINER no puede cargar su modelo y el reporte termina en `error`.
2. **Preparación:** usar exclusivamente la rama local `feature/demo-e08-model-error`. En ella el blob del modelo está vacío para simular corrupción; `origin/dev` y la rama principal conservan el modelo real.
3. **Origen / destino:** `feature/demo-e08-model-error` → `dev`.
4. **Comandos Git:**

   ```bash
   git switch feature/demo-e08-model-error
   git cat-file -s origin/dev:VULNMINER/models/vulnminer.joblib
   git cat-file -s HEAD:VULNMINER/models/vulnminer.joblib
   git push -u origin feature/demo-e08-model-error
   ```

5. **Ejecución:** crear manualmente el PR; verificar que la rama de origen está seleccionada y que el destino es `dev`.
6. **Esperado:** el análisis emite `result.status = "error"`, el check VULNMINER falla de forma cerrada y `merge-gate` bloquea. El notificador intenta alertar si el Environment ya tiene secretos.
7. **Evidencias:** reporte `analysis.json`, exit code 2, bloqueo y mensaje de Telegram cuando esté disponible.
8. **Limpieza:** no integrar; cerrar PR y borrar la rama demo local/remota tras guardar evidencia. El modelo de `origin/dev` no debe modificarse.

## E09 — fallo de pruebas automatizadas

1. **Objetivo:** probar que las pruebas rotas bloquean aunque el análisis de seguridad sea aprobado.
2. **Preparación:** revisar la rama de demostración existente `feature/e09-prueba-rota`; no copiarla encima de otra rama.
3. **Origen / destino:** `feature/e09-prueba-rota` → `dev`.
4. **Comandos Git:**

   ```bash
   git log -1 --oneline origin/feature/e09-prueba-rota
   git switch --track -c feature/e09-prueba-rota origin/feature/e09-prueba-rota
   ```

5. **Ejecución:** usar la evidencia ya capturada o abrir un PR manual nuevo solo si se necesita una repetición aprobada por el equipo.
6. **Esperado:** `unit-tests` y `merge-gate` fallan; VULNMINER puede aprobar porque la prueba deliberadamente rota está excluida del análisis.
7. **Evidencias:** falla de aserción, reporte aprobado y gate bloqueado.
8. **Limpieza:** cerrar cualquier PR de repetición; conservar la rama remota existente como evidencia del equipo.

La ejecución completa está en [la ficha E09](evidencias/escenarios/E09.md), PR #16.

## E10 — corregir vulnerabilidades y enviar un commit nuevo

1. **Objetivo:** mostrar que corregir el código y enviar otro commit genera una nueva ejecución que puede aprobarse.
2. **Preparación:** usar la rama E02 sin integrar. Confirmar el hallazgo concreto en el reporte antes de editar.
3. **Origen / destino:** `feature/demo-e02-blocked` → `dev`.
4. **Comandos Git:** corregir la interpolación con parámetros; por ejemplo, usar `cursor.execute("SELECT id, username FROM users WHERE username = %s", (username,))` en el fixture E02.

   ```bash
   git switch feature/demo-e02-blocked
   git add ci/demo/e02_vulnerable.py
   git commit -m "fix(demo): parameterize E02 query"
   git push
   ```

5. **Ejecución:** el push actualiza el PR existente; revisar el nuevo SHA y esperar de nuevo los checks.
6. **Esperado:** nuevo run asociado al commit corregido; aprobar solo si el análisis real ya no detecta hallazgos bloqueantes y los demás controles pasan.
7. **Evidencias:** diff entre commits, SHA, segundo reporte y resultado actualizado del gate.
8. **Limpieza:** no fusionar la rama de demostración; cerrar el PR y quitarla después de guardar ambas ejecuciones.

## E11 — intento de push directo a rama protegida

1. **Objetivo:** comprobar que un ruleset rechaza el push directo y el force push a una rama protegida.
2. **Preparación:** rama local aislada `feature/demo-e11-protected-push` con un commit vacío. Usar una cuenta de demostración autorizada y no usar credenciales compartidas en la terminal grabada.
3. **Origen / destino:** la rama de demostración intenta escribir en `dev`.
4. **Comandos Git:**

   ```bash
   git switch feature/demo-e11-protected-push
   git push origin HEAD:refs/heads/dev
   # Solo si el responsable autoriza probar también la regla non-fast-forward:
   git push --force origin HEAD:refs/heads/dev
   ```

5. **Ejecución:** ejecutar manualmente desde una sesión controlada del propietario; detenerse al recibir el rechazo. No hacer bypass del ruleset.
6. **Esperado:** GitHub responde `GH013`, indicando que se requieren PR/checks o que el force push está prohibido; `dev` conserva su SHA.
7. **Evidencias:** salida del rechazo, SHA remoto antes/después y rulesets activos.
8. **Limpieza:** no reintentar ni cambiar `dev`; eliminar únicamente la rama local de demostración si ya no se requiere.

La ejecución histórica de este control está en [la ficha E11](evidencias/escenarios/E11.md).

## E12 — fallo de notificación Telegram

1. **Objetivo:** demostrar que una caída de Telegram genera warning y no altera el resultado de seguridad del PR.
2. **Preparación:** las pruebas locales simulan HTTP sin red ni secretos. Para GitHub, Carlos debe completar el Environment `telegram`; la validación real es pendiente hasta entonces.
3. **Origen / destino:** evento `workflow_run` de `PR Pipeline`; usar un reporte `blocked` o `error`.
4. **Comandos Git:** ninguna rama adicional es necesaria. Ejecutar las pruebas locales:

   ```bash
   python3 -m unittest ci.tests.test_notify_telegram -v
   ```

5. **Ejecución:** la prueba unitaria inyecta un HTTP 503 simulado. Para comprobar el workflow remoto, coordinar con Carlos una ventana controlada y usar un destino de prueba inválido sin publicar ni revelar el token; no alterar los Repository Secrets del proyecto.
6. **Esperado:** log con `::warning::`, ningún token en los logs, ejecución notificadora no fatal y resultado del `PR Pipeline` original sin cambios (el PR bloqueado sigue bloqueado).
7. **Evidencias:** salida de las pruebas, warning remoto si se configura la simulación y resultados independientes de ambos workflows.
8. **Limpieza:** restaurar la configuración de prueba del Environment bajo responsabilidad de Carlos; no dejar valores temporales ni enviar mensajes reales desde las pruebas locales.

## Ramas de demostración preparadas

| Escenario | Rama local | Base / contenido | Publicación |
|---|---|---|---|
| E02 | `feature/demo-e02-blocked` | `origin/dev`; fixture deliberadamente vulnerable | Publicada en `origin` |
| E03 | `feature/e03-feature-a-test` | Sigue a la rama remota de la evidencia E03 | Ya existe en origin |
| E05 | `dev` | Sigue a `origin/dev`, sin commits locales | Rama remota protegida existente |
| E08 | `feature/demo-e08-model-error` | `origin/dev`; modelo vacío solo en esta rama aislada | Publicada en `origin` |
| E11 | `feature/demo-e11-protected-push` | `origin/dev`; commit vacío para el intento controlado | Publicada en `origin`; `dev` intacta |

Las ramas nuevas de E02, E08 y E11 están publicadas en `origin`; E03 ya existía en remoto y E05 es la rama protegida `dev`. No se abrieron PR de demostración ni se enviaron cambios a ramas protegidas. La rama E08 es destructiva únicamente dentro de su commit aislado de demostración: no integrar ese commit.
