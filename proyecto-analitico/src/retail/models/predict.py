"""Inferencia: recomienda productos usando el modelo registrado en MLflow.

TODO (estudiante): implementa `cargar_modelo` y `recomendar_categorias`.
Corre `pytest tests/test_models.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

import mlflow.pyfunc
import pandas as pd


def cargar_modelo(nombre_registro: str, alias_o_version: str = "campeon", tracking_uri: str | None = None):
    """Carga un modelo del MLflow Model Registry por alias o versión.

    Debe aceptar tanto un alias (URI `models:/<nombre>@<alias>`) como un
    número de versión (URI `models:/<nombre>/<version>`).
    """
    # TODO: si se da tracking_uri, configúralo; construye la URI correcta
    # según si alias_o_version es un número o un texto, y cárgala con
    # mlflow.pyfunc.load_model.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def recomendar_categorias(modelo_pyfunc, user_ids: list[str]) -> pd.DataFrame:
    """Recibe un modelo cargado con `cargar_modelo` (interfaz `mlflow.pyfunc`) y
    debe devolver, por usuario, sus categorías preferidas de afinidad histórica.

    Returns
    -------
    DataFrame con columnas `user_id` y `categorias_preferidas`.
    """
    # TODO: arma un DataFrame con una columna user_id a partir de
    # `user_ids`, llama modelo_pyfunc.predict sobre él, y agrega el
    # resultado como columna categorias_preferidas.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
