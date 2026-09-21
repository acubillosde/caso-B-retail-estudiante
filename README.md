# Kivo (caso-B-retail) — progresión de madurez MLOps

## Ramas (acumulativas -- cada una nace de la anterior)

- `nivel-0-manual` -- notebook único, sin ninguna herramienta de MLOps.
- `nivel-1-semiautomatizado` -- proyecto modular + MLflow + DVC.
- `nivel-2-cicd` -- + orquestación con Airflow y tests automatizados.
- `nivel-3-gobernanza` -- + monitoreo de drift y explicabilidad.

Compara cualquier par con `git diff <rama-A> <rama-B>` para ver exactamente qué cambia al subir de nivel.

## Nivel 1 — Semi-automatizado (agregado sobre Nivel 0)

La lógica se migró a un paquete modular (`proyecto-analitico/src/retail/{features,models,validation}/`). `models/train.py` ya registra cada corrida en MLflow (`mlflow.pyfunc`, porque el "modelo" son tablas, no un estimador de sklearn) -- eso ya viene incluido en el proyecto analítico. Lo genuinamente nuevo en este nivel es **DVC**: `nivel1-versionado-dvc.ipynb` versiona el dataset de interacciones con el mismo comando que usarías en la raíz de este repo.

> **Nota de extracción:** este repo asume `curso-mlops` e `infra-curso-mlops` clonados como hermanos (mismo directorio padre) -- ver sus propios READMEs para el detalle de cada dependencia externa (`datasets-sinteticos/`, el stack de Postgres/Airflow/MLflow).
