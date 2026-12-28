# Validación sobre un proyecto externo

El laboratorio exige probar la herramienta sobre proyectos que no se usaron
durante el entrenamiento y analizar los errores. Esta validación es independiente
de las métricas del corpus: mide si el modelo y las señales localizan hallazgos
útiles en código real, y cuántos son falsos positivos.

## Protocolo

1. Elegir un repositorio público de microservicios en un lenguaje soportado
   (Java/Spring, Python/FastAPI/Flask, JavaScript/Express o TypeScript/NestJS).
2. Fijar un commit y clonarlo en un directorio temporal.
3. Ejecutar:

```bash
vulnminer scan /ruta/al/proyecto \
  --standards owasp2025,api2023 \
  --format json,html \
  --output ./reportes
```

4. Revisar manualmente cada hallazgo y clasificarlo como:
   - `tp`: la evidencia respalda el problema y la categoría;
   - `fp`: la evidencia no respalda el problema o la categoría;
   - `uncertain`: requiere contexto, ejecución o revisión experta.
5. Registrar la revisión en un CSV:

```csv
finding_id,verdict,notes
40D97215299F,tp,SSRF confirmado: el destino viene de req.query
854CA848FAB5,uncertain,Asignación masiva: falta verificar autorización
```

6. Generar el resumen:

```bash
python scripts/external_validation.py \
  --project /ruta/al/proyecto \
  --name spring-petclinic \
  --commit <sha> \
  --review-csv revision.csv
```

El resultado se escribe en `reports/external_validation.json` y
`reports/external_validation/<nombre>/analysis.{json,html}`. El informe técnico
lo incorpora automáticamente.

## Criterios de revisión

- **Evidencia:** la línea citada debe contener el patrón y la ruta de datos debe
  ser plausible. Una coincidencia léxica sin contexto no es un TP.
- **Categoría:** debe existir una relación defendible entre la evidencia/CWE y la
  categoría OWASP asignada. El filtro de consistencia CWE–OWASP reduce etiquetas
  cruzadas, pero no sustituye la revisión.
- **Severidad:** no se usa para confirmar el hallazgo; es una estimación.
- **Ubicación:** los hallazgos sin línea localizada no deben presentarse como
  evidencia precisa.

## Riesgos observados que la validación debe medir

- **Falsos positivos léxicos:** palabras de comentarios, textos localizados o
  documentación que coinciden con un patrón. El scanner omite archivos
  `messages*.properties`, pero pueden existir otros casos.
- **Hallazgos de archivo completo:** cuando ninguna línea delata el fallo, el modelo puntúa el
  archivo entero y puede bloquear. La línea que indica es la que más pesa en el puntaje, no
  siempre la del fallo: hay que leer el archivo.
- **Sobre-asignación multietiqueta:** el modelo puede predecir más de una
  categoría. El filtro CWE–OWASP limita las categorías sin relación documentada,
  pero la revisión manual sigue siendo necesaria.
- **Distribución distinta:** los benchmarks OWASP y Semgrep son más regulares que
  un repositorio productivo; la caída de rendimiento es esperable.

## Resultado de la ejecución de referencia

El snapshot de la ejecución local se completa después de reentrenar el modelo y
ejecutar el comando anterior. No se debe afirmar generalización sin este resultado.

## Resultados de la ejecución de referencia

| Proyecto | Commit | Archivos | Candidatos | TP | FP | Dudosos |
|---|---|---:|---:|---:|---:|---:|
| Spring PetClinic Microservices | `388d37d5d3cce226533390f700ccbfde332b4abe` | 175 | 1 | 0 | 1 | 0 |
| OWASP crAPI | `b5fc307f3e5f875809b095b771108ef342a33724` | 424 | 84 | 24 | 54 | 6 |

Todos los candidatos están revisados. Modelo evaluado:
`sha256 00bc363fc0ca946510e94f73483a28778d89e8c5ad4ecabb6a9a4ab7edb888d6`
(generado `2026-12-28T01:13:06Z`).

Los repositorios usados son
[spring-petclinic-microservices](https://github.com/spring-petclinic/spring-petclinic-microservices)
y [OWASP/crAPI](https://github.com/OWASP/crAPI). Los detalles completos están en
`reports/external_validation.json`, `reports/external_validation_crapi.json` y los
reportes HTML/JSON de `reports/external_validation/`. Las revisiones manuales
están en `reports/reviews/`.

> Este snapshot está ligado al hash de modelo indicado. Si reentrena, vuelva a
> ejecutar el escaneo y actualice la revisión; el informe marca la sección como
> obsoleta cuando el hash no coincide.

### Spring PetClinic (control seguro)

El proyecto es Java/Spring Boot y no está pensado como aplicación vulnerable. El escaneo produjo
un solo aviso, que no bloquea: una referencia de imagen en una prueba de Helm (CWE-829, sin
categoría OWASP), ya revisada como falso positivo. La versión anterior producía cinco
candidatos y uno bloqueaba.

### OWASP crAPI (proyecto deliberadamente vulnerable)

crAPI es una API intencionalmente vulnerable. El escaneo produjo 84 candidatos y se revisaron
todos. «Antes» es la versión previa a este cambio, con los mismos criterios de revisión:

| Resultado | Antes | Ahora |
|---|---:|---:|
| Fallos reales que bloquean | 22 | 19 |
| Fallos reales con aviso | 2 | 5 |
| Falsas alarmas que bloquean | 51 | 41 |
| Falsas alarmas con aviso | 4 | 13 |
| Dudosos | 6 | 6 |

- **Verdaderos positivos (24):** diez conexiones que no verifican el certificado TLS
  (A04/API10); siete funciones sin control de acceso (A01/API1), como leer pedidos o informes
  ajenos y crear productos; dos SSRF (A01/API7), en `contact_mechanic` y en la carga de la clave
  desde el encabezado JKU; dos respuestas con CORS abierto (A02/API8); dos tokens de sesión
  escritos en la consola del navegador (A09); y una lectura de archivos fuera de su carpeta
  (A01).
- **Falsos positivos (54):** 39 de los 41 que bloquean son el mismo caso, un `fetch` del
  cliente web a su propio servicio, que no es SSRF porque sale del navegador.
- **Dudosos (6):** dependen del despliegue o de la intención, como `debug=True` en un archivo que
  en producción arranca con otro comando.

Aquí el cambio quita ruido, pero también bloquea tres fallos reales menos: los dos SSRF ahora solo
avisan y ya no se señala una contraseña escrita en un ConfigMap de Kubernetes. A cambio, avisa de la
lectura de archivos, que antes no veía. Las reglas `tls_verification_disabled` y `debug_enabled`
se ampliaron después de ver este proyecto, así que en esos casos crAPI ya no es una medida
independiente.

### Reglas de control ausente en proyectos corrientes

Seis proyectos mantenidos que no se usaron para escribir las reglas: BookStack
(`173fd868bc41`), Halo (`90e67e1c83b7`), Mealie (`52fa3ab9b9fa`), Immich (`9fb8ce76f51f`),
nestjs-boilerplate (`9620f159eefe`) y node-express-boilerplate (`179ae84efec6`). Suman 8.587
archivos y 571 funciones que reciben un usuario, una credencial o una firma. Se cuentan solo
los hallazgos de las reglas nuevas:

| Resultado | Primera pasada | Tras corregir |
|---|---:|---:|
| Bloquean, fuera de las pruebas | 8 | 1 |
| Bloquean, en código de prueba | 3 | 3 |
| Avisos bajos | 3 | 1 |

La primera pasada es la medida independiente. Sus 8 falsos positivos estaban en cuatro archivos
de BookStack; 7 eran funciones que siempre deniegan, que ya no se señalan. Los de pruebas no
afectan a este repositorio, porque `.vulnminerignore` excluye esas carpetas.

### Falsas alarmas en proyectos corrientes

Un proyecto mantenido no debería tener muchos archivos bloqueados. Archivos que bloquean un PR
antes y después de este cambio (`reports/end_to_end.json`). En los ocho primeros no se cuentan
pruebas, documentación ni traducciones:

| Proyectos | Archivos | Antes | Ahora |
|---|---:|---:|---:|
| Que nadie había mirado: Apollo, Firefly III, Ghostfolio y Paperless-ngx | 4.147 | 108 (2,6 %) | 19 (0,5 %) |
| Usados para corregir el escáner: BookStack, Halo, Immich y Mealie | 4.854 | 358 (7,4 %) | 29 (0,6 %) |
| Conocidos desde antes: PetClinic, RealWorld y dos plantillas de Node | 955 | 21 (2,2 %) | 5 (0,5 %) |
| SecureShop, este repositorio | 210 | 4 (1,9 %) | 0 (0,0 %) |

La primera fila es la medida independiente: se tomó antes de que nadie mirara esos proyectos, y las
reglas ampliadas después no cambian la cifra. De los 19 bloqueos que quedan, ninguno viene de
puntuar el archivo completo: salen de señales y reglas, por ejemplo MD5 para detectar archivos
repetidos o HTML con textos fijos. No se auditó cada uno, así que alguno podría ser un fallo real.

Commits de los cuatro primeros: Apollo `a8eeeb618a0d`, Firefly III `6534e3281474`, Ghostfolio
`9da10c53518b` y Paperless-ngx `63f3258b67a5`.

### Uso en el informe y en la demostración

El informe técnico (`docs/INFORME_TECNICO.md`) incorpora esta tabla. En la
demostración se debe explicar que el proyecto de control no sustituye a la
validación sobre un proyecto vulnerable: ambos aportan evidencia distinta. No se
debe afirmar que la herramienta "detecta todas las vulnerabilidades" ni que la
revisión de crAPI equivale a una auditoría completa.
