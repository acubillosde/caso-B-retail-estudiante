""""Entrenamiento" del modelo de recomendación: materializa popularidad + afinidad.

No hay un `.fit()` de scikit-learn aquí -- el "modelo" de este caso son
dos tablas (popularidad ajustada reciente, afinidad histórica por
usuario), calculadas con una fecha de corte fija (política anti-leakage:
nunca deben usar compras posteriores a esa fecha). Deben versionarse
igual en el MLflow Model Registry envolviéndolas en `ModeloRecomendacion`
(`mlflow.pyfunc`), para que el resto del proyecto (predict, la CLI, el
DAG) las trate exactamente como trataría cualquier otro modelo.

TODO (estudiante): implementa los métodos de `ModeloRecomendacion` y de
`_ModeloRecomendacionPyfunc`, `evaluar_afinidad` y `entrenar`. Corre
`pytest tests/test_models.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import mlflow
import mlflow.pyfunc
import pandas as pd

from retail.data.loader import cargar_interacciones
from retail.features.build_features import calcular_afinidad_historica, calcular_popularidad_ajustada


class ModeloRecomendacion:
    """Envuelve las tablas de popularidad y afinidad con una API de recomendación simple."""

    def __init__(self, popularidad: pd.DataFrame, afinidad: pd.DataFrame, top_n: int):
        self.popularidad = popularidad
        self.afinidad = afinidad
        self.top_n = top_n

    def recomendar_por_categoria(self, categoria: str, n: int | None = None) -> list[str]:
        """Estrategia A: top-N productos más comprados recientemente en esa categoría."""
        # TODO: filtra self.popularidad por `categoria`, toma las primeras
        # `n` filas (o self.top_n si n es None) y devuelve su product_id.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    def categorias_preferidas(self, user_id: str, n: int = 2) -> list[str]:
        """Estrategia B: top-N categorías históricamente más compradas por ese usuario."""
        # TODO: filtra self.afinidad por `user_id`, toma las primeras `n`
        # filas y devuelve su categoria.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")


class _ModeloRecomendacionPyfunc(mlflow.pyfunc.PythonModel):
    """Adaptador para que `ModeloRecomendacion` se pueda registrar y cargar
    como cualquier otro modelo de MLflow (`mlflow.pyfunc.load_model`)."""

    def __init__(self, modelo: ModeloRecomendacion):
        self.modelo = modelo

    def predict(self, context, model_input: pd.DataFrame) -> pd.Series:
        """`model_input` debe traer una columna `user_id` -- debe devolver, por
        fila, la lista de categorías preferidas de ese usuario."""
        # TODO: aplica self.modelo.categorias_preferidas sobre la columna
        # user_id de model_input.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def evaluar_afinidad(
    data: pd.DataFrame, modelo: ModeloRecomendacion, fecha_corte: pd.Timestamp
) -> dict[str, Any]:
    """¿La categoría comprada después de `fecha_corte` está en el top-2 de
    afinidad histórica del usuario? -- la métrica de validación fuera de
    muestra de la Estrategia B.

    Returns
    -------
    Diccionario con `acierto_top2` (fracción 0-1, o NaN si no hay compras
    futuras que evaluar) y `n_compras_evaluadas`.
    """
    # TODO: filtra compras ("purchase") con fecha >= fecha_corte, y para
    # cada una verifica si su categoria está en
    # modelo.categorias_preferidas(user_id, n=2). Devuelve la fracción de
    # aciertos y el número de compras evaluadas.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def entrenar(
    config: dict[str, Any],
    fecha_corte: str | pd.Timestamp,
    tracking_uri: str | None = None,
    registrar: bool = False,
    engine=None,
) -> dict[str, Any]:
    """Materializa popularidad + afinidad a partir de `fecha_corte`, evalúa y
    loguea en MLflow.

    Returns
    -------
    Diccionario con, al menos, `run_id`, `metricas` (ver `evaluar_afinidad`)
    y `modelo` (la instancia de `ModeloRecomendacion` ya entrenada).
    """
    # TODO, en orden:
    # 1. Resuelve tracking_uri desde config si no se dio; convierte
    #    fecha_corte a pd.Timestamp; configura mlflow (set_tracking_uri,
    #    set_experiment con config["modelos"]["experimento_mlflow"]).
    # 2. Carga los datos con data.loader.cargar_interacciones, calcula
    #    popularidad y afinidad con las funciones de features.build_features,
    #    y arma un ModeloRecomendacion.
    # 3. Evalúa con evaluar_afinidad.
    # 4. Dentro de un mlflow.start_run(): loguea parámetros relevantes y las
    #    métricas, y loguea el modelo con mlflow.pyfunc.log_model
    #    (envuelto en _ModeloRecomendacionPyfunc; registered_model_name
    #    solo si `registrar`).
    # 5. Devuelve el resumen con la forma documentada arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
