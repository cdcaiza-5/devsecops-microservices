# Pruebas unitarias: 1.000 fragmentos OWASP

## Ejecución

Desde la raíz del dataset, en PowerShell, CMD o terminal:

```sh
python tests/run_tests.py
python tests/run_tests.py --language python
python tests/run_tests.py --language javascript
python tests/run_tests.py --language typescript
python tests/run_tests.py --language java
python tests/run_tests.py --language php
python tests/run_tests.py --report tests/results.json
```

Requisitos: Python 3.10+, Node.js 18+, TypeScript (`tsc`) 5.x, JDK 17+, PHP CLI 8.0+. Cada ejecutable debe estar disponible en PATH. No se requieren dependencias de terceros para los tests, servidores, bases de datos ni acceso a red. TypeScript requiere el compilador instalado. Se emplean asistentes de aserción locales, no JUnit/Jest/PHPUnit. Los archivos Java y JS/TS se ensamblan o compilan en un directorio temporal; no se modifica el código fuente original. Se verificó en Linux, no en Windows.

## Qué comprueban las pruebas

Cada fragmento tiene un archivo de prueba individual con dos escenarios. El primero comprueba el comportamiento de referencia y el segundo cambia datos, simula fallos o comprueba una respuesta alternativa. Para operaciones de laboratorio se verifica el nombre y los argumentos exactos del método invocado, el resultado, las excepciones esperadas y la salida de registro cuando corresponde. Las llamadas SQL se capturan con stubs sin ejecutar consultas. Las funciones hash se contrastan con valores esperados. Las funciones aleatorias se comprueban por rango, no por calidad criptográfica. Los casos de URL usan dominios reservados `.invalid` y mocks sin red. Los casos de error usan excepciones locales. Algunos escenarios ilustran límites de seguridad; otros comprueban delegación o variación del resultado. Los objetos `Lab` son dobles de prueba, no implementaciones de producción.

**Interpretación:** son pruebas de caracterización del comportamiento actual, no pruebas de aceptación de una implementación segura. Una prueba aprobada puede demostrar que el código conserva una debilidad intencional; no demuestra explotabilidad, ausencia de vulnerabilidades ni corrección de una clasificación OWASP/CWE. No todos los escenarios secundarios son pruebas negativas de seguridad. No se ejecutó SAST/DAST/SCA ni se midió cobertura de ramas. No se incorporaron fragmentos seguros adicionales. Las etiquetas siguen siendo sintéticas.

## Archivos

- `samples/`: 1.000 fragmentos originales, sin cambios.
- `tests/python/`, `tests/javascript/`, `tests/typescript/`, `tests/java/`, `tests/php/`: 200 archivos `test_case_*` por lenguaje y auxiliares locales.
- `tests/run_tests.py`: ejecución por lenguaje o de toda la suite.
- `tests/manifest.csv` y `tests/manifest.json`: correspondencia 1:1 entre fragmento, prueba, debilidad y estado de ejecución.
- `tests/results.json`: salida detallada de la ejecución real.
- `tests/summary.json`: resumen de resultados y versiones de herramientas.

## Resultado verificado

| Lenguaje | Fragmentos | Archivos de prueba aprobados | Escenarios aprobados |
|---|---:|---:|---:|
| Python | 200 | 200 | 400 |
| JavaScript | 200 | 200 | 400 |
| TypeScript | 200 | 200 | 400 |
| Java | 200 | 200 | 400 |
| PHP | 200 | 200 | 400 |
| Total | 1000 | 1000 | 2000 |

Para una evaluación ciega de detección de vulnerabilidades, entregar solamente `samples/` y reservar `tests/` y `metadata/` para el evaluador: los valores de prueba y etiquetas pueden revelar el comportamiento esperado.
