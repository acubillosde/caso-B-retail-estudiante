"""Pruebas de `retail.validation.checks`."""
from __future__ import annotations

import pandas as pd
import pytest

from retail.features.build_features import calcular_afinidad_historica, calcular_popularidad_ajustada
from retail.validation.checks import (
    estimar_costo_pipeline,
    verificar_sin_leakage_temporal,
    verificar_umbral_drift,
)


def test_verificar_sin_leakage_temporal_pasa_con_tablas_correctas(df_interacciones, config):
    fecha_corte = pd.Timestamp("2023-11-01")
    popularidad = calcular_popularidad_ajustada(df_interacciones, fecha_corte, config)
    afinidad = calcular_afinidad_historica(df_interacciones, fecha_corte)
    verificar_sin_leakage_temporal(popularidad, afinidad, df_interacciones, fecha_corte)  # no debe lanzar


def test_verificar_sin_leakage_temporal_falla_si_se_cuela_afinidad_futura(df_interacciones, config):
    fecha_corte = pd.Timestamp("2023-11-01")
    popularidad = calcular_popularidad_ajustada(df_interacciones, fecha_corte, config)
    afinidad_contaminada = pd.DataFrame(
        {"user_id": ["999999"], "categoria": ["electronica"], "n_compras": [1]}
    )
    with pytest.raises(AssertionError, match="LEAKAGE"):
        verificar_sin_leakage_temporal(popularidad, afinidad_contaminada, df_interacciones, fecha_corte)


def test_verificar_umbral_drift_dispara_alerta_bajo_el_umbral(config):
    resultado = verificar_umbral_drift(0.1, config)
    assert resultado["alerta_disparada"]

    resultado_ok = verificar_umbral_drift(0.9, config)
    assert not resultado_ok["alerta_disparada"]


def test_estimar_costo_pipeline(config):
    resultado = estimar_costo_pipeline(12, config)
    assert resultado["costo_anual_estrategia_c_usd"] < resultado["costo_anual_estrategia_b_usd"]
    assert resultado["ahorro_anual_usd"] > 0
