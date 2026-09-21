"""Construcción de las señales del plan analítico técnico del Caso B.

A diferencia de banca/fintech/salud, aquí "features" no es una matriz
(X, y) para un clasificador: son las tablas que Sprint 1/2 piden --
embudo, participación de categoría, popularidad ajustada y afinidad
histórica. Todas deben vivir aquí, una sola vez, para que `models.train`,
`models.predict`, `validation.checks` y el notebook de EDA las llamen
igual.

TODO (estudiante): implementa las funciones de abajo siguiendo el "Plan
analítico técnico" de `caso.md` (Sprint 1: embudo, participación de
categoría, overlap top-N como métrica exploratoria de drift; Sprint 2:
popularidad ajustada y afinidad histórica, con política anti-leakage
temporal). Corre `pytest tests/test_features.py -v` para autoevaluar tu
implementación contra estas mismas firmas.
"""
from __future__ import annotations

from typing import Any

import pandas as pd


def calcular_embudo(data: pd.DataFrame) -> pd.DataFrame:
    """Embudo view -> cart -> purchase por mes (Sprint 1, Exhibit 1).

    Returns
    -------
    Un DataFrame indexado por mes, con una columna por valor de `evento`
    (conteo de interacciones) y una columna `conversion` = purchase / view.
    """
    # TODO: agrupa `data` por mes (a partir de `fecha`) y por `evento`,
    # cuenta interacciones, y agrega la columna de conversión.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def calcular_participacion_categoria(
    data: pd.DataFrame, fecha_corte_temporada: str
) -> pd.DataFrame:
    """Participación de cada categoría en compras, antes vs. después de una fecha
    de corte (Sprint 1, Exhibit 2 -- ej. inicio de temporada alta).

    Returns
    -------
    Un DataFrame indexado por categoría, con columnas `baja_temporada`,
    `alta_temporada` (participación normalizada, 0-1) y `cambio_pp`
    (diferencia en puntos porcentuales), ordenado por `cambio_pp`
    descendente.
    """
    # TODO: filtra solo eventos "purchase", divide en dos ventanas por
    # fecha_corte_temporada, calcula la participación normalizada de cada
    # categoría en cada ventana (value_counts(normalize=True)), y arma la
    # tabla comparativa documentada arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def _top_n(serie_conteo: pd.Series, n: int) -> set:
    """Los N valores más frecuentes de una Series de conteos, como set."""
    # TODO: ordena serie_conteo descendente, toma los primeros n, y
    # devuelve su índice como set.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def calcular_overlap_topn(
    data: pd.DataFrame,
    fecha_referencia: pd.Timestamp,
    fecha_actual: pd.Timestamp,
    columna: str = "categoria",
    n: int = 10,
    ventana_dias: int = 30,
) -> float:
    """Overlap del top-N (por `columna`) entre dos ventanas de tiempo (Sprint 1,
    Exhibit 3 -- la métrica de drift propuesta, corrida de forma continua).

    Cada ventana cubre `ventana_dias` días terminando justo antes de la
    fecha respectiva (`fecha_referencia`/`fecha_actual`). Debe devolver
    `float("nan")` si alguna de las dos ventanas no tiene compras.

    Returns
    -------
    Fracción (0-1) de overlap entre los dos top-N: `|top_ref ∩ top_act| / n`.
    """
    # TODO: filtra "purchase" en cada ventana de ventana_dias terminando en
    # fecha_referencia/fecha_actual respectivamente, calcula el top-N de
    # `columna` en cada una con _top_n, y devuelve la fracción de overlap.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def calcular_popularidad_ajustada(
    data: pd.DataFrame, fecha_corte: pd.Timestamp, config: dict[str, Any]
) -> pd.DataFrame:
    """Estrategia A (Sprint 1): ranking de productos por compras en una ventana
    reciente ANTERIOR a `fecha_corte`.

    Política anti-leakage (Sprint 2): nunca debe incluir compras en o
    después de `fecha_corte` -- un modelo no puede usar el evento del
    mismo día (o futuro) como señal para predecirlo.

    Returns
    -------
    DataFrame con columnas `categoria`, `product_id`,
    `compras_ventana_reciente`, ordenado descendente por esa última.
    """
    # TODO: usa config["features"]["ventana_dias_popularidad"] para
    # definir la ventana [fecha_corte - ventana_dias, fecha_corte), filtra
    # "purchase" en ese rango, y cuenta compras por (categoria, product_id).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def calcular_afinidad_historica(data: pd.DataFrame, fecha_corte: pd.Timestamp) -> pd.DataFrame:
    """Estrategia B (proxy de collaborative filtering, Sprint 2): categorías
    preferidas por usuario, usando SOLO historial estrictamente anterior
    a `fecha_corte` -- misma política anti-leakage que `calcular_popularidad_ajustada`.

    Returns
    -------
    DataFrame con columnas `user_id`, `categoria`, `n_compras`, ordenado
    por usuario y luego por `n_compras` descendente.
    """
    # TODO: filtra "purchase" con fecha estrictamente anterior a
    # fecha_corte, cuenta compras por (user_id, categoria), y ordena.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
