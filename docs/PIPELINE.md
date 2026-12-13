# Pipeline DevSecOps

Dos workflows aplican los controles de la tabla 2 del enunciado. Los jobs llaman a
los objetivos del `Makefile`, así que cada control se puede repetir en local con el
mismo comando. Las excepciones son la validación de ramas y la de protección, que
son scripts de `ci/` y no necesitan el stack.

| Workflow | Se dispara con | Qué hace |
|---|---|---|
| `PR Pipeline` ([`pr-pipeline.yml`](../.github/workflows/pr-pipeline.yml)) | PR hacia `dev`, `test` o `main`: al abrirlo, con cada commit nuevo, al reabrirlo y al editarlo | Ejecuta los controles de la etapa que corresponde a la rama destino |
| `Post-merge` ([`post-merge.yml`](../.github/workflows/post-merge.yml)) | Push a `dev`, `test` o `main`, es decir, cada merge | Repite los controles de la etapa sobre el código integrado (secciones 5.4 y 5.5); en `main` registra la versión estable (5.6) |

## Checks por etapa

Los nombres de los checks son iguales en las tres ramas. Cada ruleset exige los de
su etapa.

| Check | Ejecuta | dev | test | main |
|---|---|:-:|:-:|:-:|
| `branch-policy` | `ci/validate_branches.py` | ✓ | ✓ | ✓ |
| `build` | `make build` | ✓ | ✓ | ✓ |
| `vulnminer` | `make install-vulnminer`, `make scan` y, si cambia `VULNMINER/`, `make test-vulnminer` | ✓ | ✓ | ✓ |
| `secret-scan` | `make secret-scan` | ✓ | ✓ | ✓ |
| `unit-tests` | `make install`, `make test-unit` | ✓ | ✓ | ✓ |
| `integration-tests` | `make install`, `make up`, `make test-integration` | ✓ | ✓ | ✓ |
| `functional-tests` | `make up`, `make test-functional` | — | ✓ | ✓ |
| `api-tests` | `make up`, `make test-api` | — | ✓ | ✓ |
| `authz-tests` | `make up`, `make test-authz` | — | ✓ | ✓ |
| `final-security` | `ci/check_branch_protection.py` | — | — | ✓ |
| `merge-gate` | Exige que los anteriores de la etapa hayan terminado en `success` | ✓ | ✓ | ✓ |

- **`branch-policy`** solo admite `feature/* → dev`, `dev → test` y `test → main`,
  siempre con ramas de este repositorio, porque un fork podría llamar `dev` a
  cualquier rama. Los demás jobs dependen de él: si la combinación no está
  permitida (E03, E04, E05), se omiten y `merge-gate` falla.
- **`vulnminer`** analiza solo los archivos que cambia el PR frente a su base, sin
  las rutas de [`.vulnminerignore`](../.vulnminerignore). Termina con 0 si el PR está
  aprobado, con 1 si hay hallazgos de severidad media o alta (E02) y con 2 si el
  análisis no se completa (E08). En los tres casos publica `analysis.md` en el
  resumen de la ejecución y sube `analysis.json`, `.html` y `.md` en el artefacto
  `vulnminer-report`, que se conserva 14 días.
- **`final-security`** consulta la API de GitHub con `gh api`, en solo lectura, y falla si `dev`,
  `test` o `main` admiten borrado o push forzado, si no exigen PR con revisión de
  CODEOWNERS o si les falta algún check de su etapa ligado a GitHub Actions. Con
  permisos de administrador también verifica que ningún ruleset tenga bypass. El
  `GITHUB_TOKEN` no tiene esos permisos, así que en el pipeline lo deja como aviso.
- **`merge-gate`** existe porque GitHub da por cumplido un check requerido cuando su
  job se omite. Falla si algún control de la etapa falló, se canceló o se omitió.

## Después del merge

`Post-merge` reutiliza `PR Pipeline` con la rama integrada como etapa. En `main`,
cuando todos los controles pasan, el job `release` crea el release
`vAAAA.MM.DD.<ejecución>` con notas generadas y adjunta el reporte de VULNMINER de
ese código.

## Seguridad del propio pipeline

- `PR Pipeline` corre con el código del PR, sin secretos y con
  `permissions: contents: read`. Los secretos de Telegram solo existen en
  `telegram-notify.yml`, que corre desde `main` y no ejecuta código del PR.
- Las acciones están fijadas por SHA, y `checkout` no deja credenciales en el
  runner.
- El título, el autor y las ramas del PR llegan a los scripts como variables de
  entorno y nunca se insertan en el texto de un comando. En `make scan` se pasan
  como `$$VAR` dentro de `SCAN_ARGS`: make las convierte en `$VAR` y el shell las
  expande entre comillas sin interpretar su contenido.
- Si se cambia la rama destino de un PR, el evento `edited` vuelve a ejecutar los
  controles. Sin él, un PR aprobado hacia `dev` podría redirigirse a `main` con los
  checks ya en verde.
- `pull_request` ejecuta la versión de los workflows, de `ci/` y del `Makefile` que
  trae el PR. Por eso CODEOWNERS exige la aprobación del otro integrante para esos
  archivos y para los que deciden qué no se analiza (ver
  [`PROTECCION_RAMAS.md`](PROTECCION_RAMAS.md)).

## Ejecución local

```bash
python3 ci/validate_branches.py feature/mi-cambio dev     # 0: permitido; 1: bloqueado
python3 -m unittest discover -s ci/tests                  # pruebas de los scripts de ci/
python3 ci/check_branch_protection.py --repository cdcaiza-5/devsecops-microservices
make scan BASE_REF=origin/dev                             # lo mismo que el job vulnminer
```
