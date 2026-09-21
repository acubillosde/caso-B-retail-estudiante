"""Chequeos de calidad -- cada uno mapeado a un requisito explícito de `caso.md`.

1. `verificar_sin_leakage_temporal` -- "nunca usar el evento de compra
   actual (o del mismo día) como feature de entrada" (Sprint 2).
2. `verificar_umbral_drift` -- overlap top-N (a nivel de categoría) por
   debajo del umbral dispara reentrenamiento automático (Sprint 2,
   Estrategia C).
3. `estimar_costo_pipeline` -- comparar el costo de reentrenamiento
   continuo (Estrategia B) contra activado por umbral (Estrategia C).

TODO (estudiante): implementa las tres funciones de abajo. Corre
`pytest tests/test_validation.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import pandas as pd


def verificar_sin_leakage_temporal(
    popularidad: pd.DataFrame,
    afinidad: pd.DataFrame,
    data: pd.DataFrame,
    fecha_corte: pd.Timestamp,
) -> None:
    """Falla si `popularidad`/`afinidad` (ya construidas) contienen una
    combinación producto/usuario-categoría que solo existe en compras
    en o después de `fecha_corte` -- es decir, si algo se coló pese al
    filtro de `features.build_features`.

    Debe reconstruir, a partir de `data` cruda, qué combinaciones son
    legítimas (aparecen en compras ESTRICTAMENTE anteriores a
    `fecha_corte`) y comparar contra lo que las tablas realmente traen --
    una red de seguridad ante un futuro cambio accidental en
    `build_features` que rompa el filtro, no una repetición del mismo
    cálculo.
    """
    # TODO:
    # 1. Filtra data a compras ("purchase") con fecha < fecha_corte --
    #    ese es el universo legítimo.
    # 2. Verifica que todo product_id en `popularidad` tenga al menos una
    #    compra legítima; si no, levanta AssertionError.
    # 3. Verifica que todo par (user_id, categoria) en `afinidad` tenga
    #    al menos una compra legítima; si no, levanta AssertionError.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def verificar_umbral_drift(overlap_topn: float, config: dict[str, Any]) -> dict[str, Any]:
    """Compara el overlap top-N (categoría) contra el umbral de alerta de `config.yaml`.

    Returns
    -------
    Diccionario con `overlap_topn`, `umbral` y `alerta_disparada` (bool,
    True si el overlap cayó POR DEBAJO del umbral).
    """
    # TODO: lee config["validacion"]["overlap_topn_umbral_alerta"] y arma
    # el diccionario de salida documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def estimar_costo_pipeline(frecuencia_disparo_anual_estrategia_c: int, config: dict[str, Any]) -> dict[str, Any]:
    """Estrategia B (reentrenamiento continuo) vs. Estrategia C (activado por umbral).

    `frecuencia_disparo_anual_estrategia_c` es cuántas veces al año el
    overlap habría cruzado el umbral con los datos históricos -- el dato
    que Sprint 2 pide estimar antes de comparar costos.

    Returns
    -------
    Diccionario con `costo_anual_estrategia_b_usd`,
    `costo_anual_estrategia_c_usd`, `ahorro_anual_usd` y
    `frecuencia_disparo_anual_estrategia_c`.
    """
    # TODO: usa config["costos"] (costo_por_reentrenamiento_usd,
    # reentrenamientos_anuales_estrategia_b) para calcular el costo anual
    # de cada estrategia y el ahorro de C frente a B.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
