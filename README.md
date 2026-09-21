# Kivo (caso-B-retail) — progresión de madurez MLOps

## Ramas (acumulativas -- cada una nace de la anterior)

- `nivel-0-manual` -- notebook único, sin ninguna herramienta de MLOps.
- `nivel-1-semiautomatizado` -- proyecto modular + MLflow + DVC.
- `nivel-2-cicd` -- + orquestación con Airflow y tests automatizados.
- `nivel-3-gobernanza` -- + monitoreo de drift y explicabilidad.

Compara cualquier par con `git diff <rama-A> <rama-B>` para ver exactamente qué cambia al subir de nivel.

## Nivel 3 — Gobernanza total (agregado sobre Nivel 2)

Se agregaron dos piezas de gobernanza continua:

- `src/retail/monitoring/drift.py` -- **no usa Evidently, a propósito** (ver su propio docstring): el caso ya define su propia métrica de drift, el overlap del top-N semana a semana, y Sprint 1 pide explícitamente correrla de forma continua. Forzar un wrapper genérico encima no habría agregado rigor. `cli.py monitorear-drift` vuelve a estar disponible en esta rama.
- `src/retail/monitoring/explicabilidad.py` -- **tampoco usa SHAP, a propósito**: el "modelo" de este caso es una tabla de popularidad y una tabla de afinidad, no una caja negra -- no hay un vector de features que explicar. Este módulo expone directamente la evidencia detrás de cada recomendación (el conteo de compras, o el historial del usuario).

El patrón que vale la pena notar: la gobernanza de Nivel 3 no es "agregar Evidently y SHAP siempre" -- es elegir la herramienta que responde la pregunta real de cada caso, y a veces esa herramienta ya es el propio código del caso.

> **Nota de extracción:** este repo asume `curso-mlops` e `infra-curso-mlops` clonados como hermanos (mismo directorio padre) -- ver sus propios READMEs para el detalle de cada dependencia externa (`datasets-sinteticos/`, el stack de Postgres/Airflow/MLflow).
