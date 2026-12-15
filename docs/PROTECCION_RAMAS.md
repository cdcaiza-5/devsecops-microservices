# Protección de ramas

`dev`, `test` y `main` están protegidas con Repository Rulesets. La configuración
vive en [`ci/rulesets/`](../ci/rulesets), y
[`ci/apply-rulesets.sh`](../ci/apply-rulesets.sh) la aplica: actualiza cada
ruleset por nombre o lo crea si no existe.

```bash
ci/apply-rulesets.sh                      # requiere gh con sesión de administrador
python3 ci/check_branch_protection.py --repository cdcaiza-5/devsecops-microservices
```

## Rulesets

| Ruleset | Ramas | Reglas |
|---|---|---|
| `ramas-principales` | `dev`, `test`, `main` | Sin borrado ni push forzado; toda integración por PR con merge commit; revisión de CODEOWNERS; una aprobación se descarta si llegan commits nuevos |
| `checks-dev` | `dev` | `branch-policy`, `build`, `vulnminer`, `secret-scan`, `unit-tests`, `integration-tests`, `merge-gate` |
| `checks-test` | `test` | Los de `dev` más `functional-tests`, `api-tests` y `authz-tests` |
| `checks-main` | `main` | Los de `test` más `final-security` |

Ningún ruleset tiene bypass, ni siquiera para administradores. Cada check requerido
está ligado a la app de GitHub Actions (`integration_id` 15368). Así, alguien con
permiso de escritura no puede marcarlo como exitoso mediante la API de estados. No
se exige que la rama esté al día con su base: `Post-merge` vuelve a ejecutar los
controles sobre el código ya integrado.

## Políticas de la sección 4.2

| Política | Cómo se cumple |
|---|---|
| 1. Sin push directo | `ramas-principales` exige PR y rechaza el push forzado (E11) |
| 2. Solo por PR | `ramas-principales`, regla `pull_request` |
| 3. Controles obligatorios | `checks-dev`, `checks-test` y `checks-main` |
| 4. Validar origen y destino | Check `branch-policy` |
| 5. Sin saltarse etapas | `branch-policy` solo admite `feature/* → dev → test → main` |
| 6. Sin omitir controles | Sin bypass; `merge-gate` falla si un control se omite |
| 7. Checks como verificaciones obligatorias | Rulesets con `required_status_checks` |
| 8. Nueva ejecución con cada commit | `PR Pipeline` corre en `synchronize` y en `edited` |
| 9. Configuración protegida | CODEOWNERS y revisión obligatoria de un propietario |

## CODEOWNERS

[`.github/CODEOWNERS`](../.github/CODEOWNERS) asigna a los dos integrantes estos
archivos:

- `.github/`, `ci/` y el `Makefile`: definen qué ejecuta cada check;
- `VULNMINER/`: el modelo, su CLI y su dataset;
- `.vulnminerignore` y `.gitleaks.toml`: deciden qué no se analiza.

Nadie aprueba su propio PR, así que un cambio en esos archivos necesita la
aprobación del otro integrante. El resto del código no exige aprobación: lo
cubren los checks.

## Secretos de Telegram

`TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID` se guardan solo como secretos del entorno
`telegram`, que acepta únicamente despliegues desde `main`:

```bash
gh secret set TELEGRAM_BOT_TOKEN --env telegram   # pide el valor sin mostrarlo
gh secret set TELEGRAM_CHAT_ID --env telegram
```
