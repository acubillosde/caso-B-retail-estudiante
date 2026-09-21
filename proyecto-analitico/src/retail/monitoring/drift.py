"""Monitoreo de drift del Caso B: overlap top-N corrido de forma continua.

A diferencia de banca/fintech/salud, aquí NO se usa Evidently: `caso.md`
(Sprint 1) ya define su propia métrica de drift -- el overlap del top-N
recomendado semana a semana frente al top-N real de ventas (Exhibit 3)
-- y Sprint 1 pide explícitamente correrla "de forma continua en vez de
solo en el postmortem". Forzar un wrapper de Evidently encima no
agregaría rigor: la métrica ya es la que el caso pide monitorear.

Este módulo es, entonces, lo que un DAG con cadencia (Nivel 3) debe
correr cada semana: recalcula el overlap contra la semana anterior y
decide si dispara alerta según `validation.checks.verificar_umbral_drift`.

TODO (estudiante): implementa las dos funciones de abajo.
"""
from __future__ import annotations

from typing import Any

import pandas as pd

from retail.features.build_features import calcular_overlap_topn
from retail.validation.checks import verificar_umbral_drift


def evaluar_drift_semanal(
    data: pd.DataFrame,
    fecha_referencia: pd.Timestamp,
    config: dict[str, Any],
    columna: str = "categoria",
) -> dict[str, Any]:
    """Overlap del top-N entre la semana de `fecha_referencia` y la semana anterior.

    Usa `config["validacion"]["top_n_categorias_drift"]` como N cuando
    `columna == "categoria"` (ver por qué en `config.yaml`), y
    `config["features"]["top_n_recomendacion"]` para cualquier otra
    columna.
    """
    # TODO: calcula fecha_anterior = fecha_referencia - 7 días, llama
    # calcular_overlap_topn(data, fecha_anterior, fecha_referencia, ...)
    # con el N y la ventana_dias_overlap correctos, y pásalo por
    # verificar_umbral_drift.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def evaluar_drift_historico(
    data: pd.DataFrame, config: dict[str, Any], columna: str = "categoria"
) -> pd.DataFrame:
    """Corre `evaluar_drift_semanal` semana a semana sobre todo el histórico --
    lo que Sprint 2 usa para estimar cuántas veces al año el umbral se
    habría cruzado (`validation.checks.estimar_costo_pipeline`).

    Returns
    -------
    DataFrame con una fila por semana evaluada, incluyendo `fecha` y las
    claves que devuelve `evaluar_drift_semanal`.
    """
    # TODO: genera un rango de fechas semanal cubriendo el histórico
    # disponible en `data["fecha"]` (deja margen al inicio para que la
    # primera ventana tenga datos), corre evaluar_drift_semanal en cada
    # una, y arma el DataFrame resultado.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
