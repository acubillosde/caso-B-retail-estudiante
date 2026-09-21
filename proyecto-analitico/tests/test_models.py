"""Pruebas de `retail.models.train`/`predict` -- sin bodega ni servidor MLflow real."""
from __future__ import annotations

import pandas as pd
import pytest

from retail.models.train import ModeloRecomendacion, entrenar, evaluar_afinidad


@pytest.fixture(autouse=True)
def _mockear_carga_de_datos(monkeypatch, df_interacciones):
    monkeypatch.setattr(
        "retail.models.train.cargar_interacciones", lambda config, engine=None: df_interacciones
    )


@pytest.fixture
def tracking_uri_local(tmp_path):
    return f"sqlite:///{tmp_path / 'mlflow.db'}"


def test_entrenar_produce_metricas(config, tracking_uri_local):
    resumen = entrenar(config, fecha_corte="2023-11-01", tracking_uri=tracking_uri_local)
    assert "acierto_top2" in resumen["metricas"]
    modelo = resumen["modelo"]
    assert isinstance(modelo, ModeloRecomendacion)


def test_modelo_recomendacion_recomendar_por_categoria(df_interacciones, config):
    from retail.features.build_features import calcular_afinidad_historica, calcular_popularidad_ajustada

    fecha_corte = pd.Timestamp("2023-11-01")
    popularidad = calcular_popularidad_ajustada(df_interacciones, fecha_corte, config)
    afinidad = calcular_afinidad_historica(df_interacciones, fecha_corte)
    modelo = ModeloRecomendacion(popularidad, afinidad, top_n=5)

    recomendados = modelo.recomendar_por_categoria("electronica", n=3)
    assert len(recomendados) <= 3


def test_evaluar_afinidad_devuelve_fraccion_entre_0_y_1(df_interacciones, config):
    from retail.features.build_features import calcular_afinidad_historica, calcular_popularidad_ajustada

    fecha_corte = pd.Timestamp("2023-11-01")
    popularidad = calcular_popularidad_ajustada(df_interacciones, fecha_corte, config)
    afinidad = calcular_afinidad_historica(df_interacciones, fecha_corte)
    modelo = ModeloRecomendacion(popularidad, afinidad, top_n=5)

    metricas = evaluar_afinidad(df_interacciones, modelo, fecha_corte)
    if metricas["n_compras_evaluadas"] > 0:
        assert 0.0 <= metricas["acierto_top2"] <= 1.0
