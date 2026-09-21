# Proyecto analítico — Caso B: Kivo (retail)

Resuelve el "Plan analítico técnico" (Sprint 1 y Sprint 2) de
[`caso.md`](../caso.md) como un paquete Python modular. Mismo principio
que [`caso-A-banca-estudiante/proyecto-analitico`](../../caso-A-banca-estudiante/proyecto-analitico/):
el notebook (`notebooks/01-eda-exploratorio.ipynb`) solo explora y
comunica; toda la lógica de negocio vive en `src/retail/`.

## Qué tiene de distinto: no hay un clasificador

A diferencia de banca/fintech/salud, este caso no entrena un modelo
paramétrico. El "modelo" (`models.train.ModeloRecomendacion`) son dos
tablas materializadas con una fecha de corte fija:

- **Popularidad ajustada** (Estrategia A, Sprint 1): ranking de
  productos por compras en una ventana reciente -- no todo el histórico
  con el mismo peso.
- **Afinidad histórica** (Estrategia B, proxy de collaborative
  filtering, Sprint 2): categorías preferidas por usuario, calculadas
  solo con compras estrictamente anteriores a la fecha de corte.

Ambas se versionan igual en el MLflow Model Registry, envueltas en un
adaptador `mlflow.pyfunc` -- `cli.py`/el DAG las tratan como tratarían
cualquier otro modelo, sin necesitar saber que por dentro son tablas y
no un `.fit()` de scikit-learn.

**Estrategia C (Sprint 2)** tampoco es un modelo: es la política de
"reentrenar solo si el overlap top-N cae bajo el umbral" -- ver
`pipelines/dag_reentrenamiento.py`, que bifurca en Airflow según esa
condición en vez de reentrenar por cadencia fija (Estrategia B).

**Sin Evidently.** `caso.md` (Sprint 1) ya define su propia métrica de
drift -- el overlap top-N corrido de forma continua -- así que
`monitoring/drift.py` la implementa directamente en vez de envolver un
wrapper genérico que no agregaría rigor (ver el docstring de ese
módulo).

```mermaid
flowchart TD
    subgraph N1["Nivel 1"]
        DATA["src/retail/data/loader.py<br/>curated_retail"]
        FEAT["src/retail/features/build_features.py<br/>embudo, popularidad, afinidad"]
        TRAIN["src/retail/models/train.py<br/>ModeloRecomendacion + MLflow (pyfunc)"]
        PRED["src/retail/models/predict.py"]
    end
    subgraph N2["Nivel 2"]
        CLI["cli.py<br/>cargar / entrenar / validar / monitorear-drift"]
        VALID["src/retail/validation/checks.py<br/>anti-leakage temporal, umbral de drift, costo"]
        TEST["tests/"]
    end
    subgraph N3["Nivel 3"]
        DAG["pipelines/dag_reentrenamiento.py<br/>bifurca: reentrena SOLO si hay alerta (Estrategia C)"]
        DRIFT["src/retail/monitoring/drift.py<br/>overlap top-N continuo"]
        REG["MLflow Model Registry"]
    end
    NB["notebooks/01-eda-exploratorio.ipynb<br/>SOLO exploración (Sprint 1)"]

    DATA --> FEAT --> TRAIN --> PRED
    FEAT --> VALID
    FEAT --> DRIFT
    TEST -.valida.-> FEAT
    TEST -.valida.-> VALID
    CLI --> DATA
    CLI --> TRAIN
    CLI --> VALID
    CLI --> DRIFT
    DAG --> CLI
    TRAIN --> REG
    NB --> DATA
    NB --> FEAT

    style NB fill:#fef3e0,stroke:#e0a02c
    style N1 fill:#eaf2fb,stroke:#2980b9
    style N2 fill:#eafaf1,stroke:#27ae60
    style N3 fill:#fbeaea,stroke:#c0392b
```

## Instalación

```bash
cd proyecto-analitico
pip install -e ".[dev]"
```

## Antes de ejecutar

```bash
cd ../../infra-curso-mlops/infra/docker
cp .env.example .env
docker compose up -d

cd ../../../curso-mlops/datasets-sinteticos/recomendacion-retail
export $(grep -v '^#' ../../../infra-curso-mlops/infra/docker/.env | xargs)
python generar_dataset_recomendacion_retail.py
psql "postgresql://data_steward_retail:$DATA_STEWARD_RETAIL_PASSWORD@localhost:5433/dw_curso_mlops" \
    -f ../../../infra-curso-mlops/infra/etl-raw-a-curated/retail.sql
```

## Cómo ejecutar

```bash
jupyter lab notebooks/01-eda-exploratorio.ipynb   # el único notebook permitido

python cli.py cargar
python cli.py entrenar --fecha-corte 2023-12-01 --tracking-uri sqlite:///mlflow.db --registrar
python cli.py validar --fecha-corte 2023-12-01
python cli.py monitorear-drift
```

**Nota sobre el top-N de categoría:** el catálogo sintético tiene 10
categorías en total -- usar top-10 para el overlap de categorías haría
que "top-N" fuera siempre el 100% del catálogo (overlap trivialmente
1.0, sin importar el drift real). `config.yaml` fija
`top_n_categorias_drift: 5`, deliberadamente distinto de
`features.top_n_recomendacion` (que sí es sobre productos, con 200 en
el catálogo).

## Cómo testear

```bash
pytest tests/ -v
```

No requieren la bodega real (`tests/conftest.py`).

## Orquestación con Airflow

```bash
pip install -e ".[airflow]"
ln -s $(pwd)/pipelines/dag_reentrenamiento.py \
    ../../infra-curso-mlops/infra/docker/airflow/dags/dag_reentrenamiento_retail.py
```

El DAG (`reentrenamiento_recomendacion_retail`) corre semanalmente,
mide el overlap top-N, y **bifurca**: solo reentrena y registra un
nuevo modelo si el overlap cayó bajo el umbral -- la Estrategia C del
caso, no un reentrenamiento por cadencia fija.
