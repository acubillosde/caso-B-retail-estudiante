# Kivo (caso-B-retail) — progresión de madurez MLOps

## Ramas (acumulativas -- cada una nace de la anterior)

- `nivel-0-manual` -- notebook único, sin ninguna herramienta de MLOps.
- `nivel-1-semiautomatizado` -- proyecto modular + MLflow + DVC.
- `nivel-2-cicd` -- + orquestación con Airflow y tests automatizados.
- `nivel-3-gobernanza` -- + monitoreo de drift y explicabilidad.

Compara cualquier par con `git diff <rama-A> <rama-B>` para ver exactamente qué cambia al subir de nivel.

## Nivel 2 — CI/CD automatizado (agregado sobre Nivel 1)

Se agregó `proyecto-analitico/pipelines/dag_reentrenamiento.py`: un DAG de Airflow que orquesta el mismo pipeline modular, llamando a las funciones de `cli.py` en vez de reimplementarlas. `proyecto-analitico/tests/` (pytest) ya viene del Nivel 1 y sigue siendo lo que valida `validation/checks.py` -- este nivel lo vuelve parte del gate automatizado, no lo duplica.

> **Nota de extracción:** este repo asume `curso-mlops` e `infra-curso-mlops` clonados como hermanos (mismo directorio padre) -- ver sus propios READMEs para el detalle de cada dependencia externa (`datasets-sinteticos/`, el stack de Postgres/Airflow/MLflow).
