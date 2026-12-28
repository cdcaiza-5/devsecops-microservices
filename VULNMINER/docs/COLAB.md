# Entrenamiento en Google Colab

El repositorio está preparado para ejecutar todo el pipeline en CPU. No se
necesita GPU. Una sesión de Colab Pro con 8 GB de RAM es suficiente; el
entrenamiento completo tarda aproximadamente 7–20 minutos y el resto del
pipeline unos 5 minutos más. En la prueba comparativa, el runtime high-RAM CPU
tardó **436 s** frente a **700 s** del equipo local de 8 núcleos; se adoptó el
modelo generado en Colab.

## Preparación

Suba o clone el repositorio completo, no solo el notebook. El notebook necesita
`data/`, `scripts/`, `src/`, `models/`, `reports/` y `examples/`. Si lo sube como
ZIP:

```python
!unzip -q VULNMINER.zip -d /content
%cd /content/VULNMINER
!python -m pip install -e .
```

Luego abra `notebooks/SEMMA.ipynb` y ejecútelo. El notebook detecta la raíz aunque
el kernel esté en `/content`; si falla, fije `ROOT_OVERRIDE` en la primera celda.

1. Suba el repositorio a Colab (o clónelo desde su Git remoto) y entre a `VULNMINER`.
2. Instale el paquete y las dependencias:

```bash
python -m pip install -q -e .
```

`data/vulnerabilities.csv`, `data/splits.csv` y `data/real_code.csv` ya están versionados y
depurados. No hace falta descargar ninguna fuente para entrenar. Solo ejecute
`python scripts/clean_dataset.py` si reconstruye el dataset desde las fuentes.

## Ejecución completa

```bash
bash scripts/run_all.sh
```

El script ejecuta, en orden:

1. `scripts/explore.py`: estadísticas, tablas y gráficos exploratorios.
2. `scripts/train.py`: 38 pruebas de validación, modelos finales y serialización
   en `models/vulnminer.joblib`.
3. `scripts/end_to_end.py`: mide el escáner completo sobre la prueba curada y arreglos reales.
4. `scripts/analyze_errors.py`: análisis de falsos positivos/negativos.
5. `scripts/ablation.py --retrain`: comparación contra la línea base de
   señales y ablación de las variables estáticas y del código real.
6. `scripts/coverage_report.py`: matriz de cobertura por lenguaje y framework.
7. `scripts/plots.py`: matrices, F1 por categoría, particiones y sensibilidad al umbral.
8. `scripts/build_report.py`: genera `docs/INFORME_TECNICO.md` con las métricas reales.
9. `python -m unittest discover -s tests`: verifica dataset, particiones, reportes,
   descubrimiento de servicios y cobertura 5 + 4.

## Ejecución por pasos

Si la sesión se interrumpe, ejecute cada paso por separado:

```bash
python scripts/explore.py
python scripts/train.py
python scripts/end_to_end.py
python scripts/analyze_errors.py
python scripts/ablation.py --retrain
python scripts/coverage_report.py
python scripts/plots.py
python scripts/build_report.py
python -m unittest discover -s tests
```

## Descargar los artefactos

Al terminar, descargue:

- `models/vulnminer.joblib`
- `reports/` completo (métricas, gráficos y análisis de errores)
- `docs/INFORME_TECNICO.md`

En el repositorio local, reemplace el modelo y los reportes por los generados
en Colab y vuelva a ejecutar los tests. La CLI no reentrena: carga el bundle.

## Notas

- El modelo se serializa con la versión de scikit-learn instalada en Colab. Si el
  entorno local usa otra versión, reentrene localmente o fije la misma versión en
  `requirements.txt`.
- Si ejecuta la CLI desde el directorio raíz de un proyecto analizado, use
  `vulnminer scan . ...` o `python -m vulnminer scan . ...` con el paquete instalado.
- La variable `VULNMINER_MODEL` permite apuntar a un modelo fuera del repositorio.
