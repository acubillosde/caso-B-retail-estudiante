"""Pruebas de `retail.features.build_features`."""
from __future__ import annotations

import pandas as pd
import pytest

from retail.features.build_features import (
    calcular_afinidad_historica,
    calcular_embudo,
    calcular_overlap_topn,
    calcular_participacion_categoria,
    calcular_popularidad_ajustada,
)


def test_calcular_embudo_tiene_conversion(df_interacciones):
    embudo = calcular_embudo(df_interacciones)
    assert "conversion" in embudo.columns
    assert (embudo["conversion"] >= 0).all()


def test_calcular_participacion_categoria_suma_uno_por_lado(df_interacciones):
    comp = calcular_participacion_categoria(df_interacciones, "2023-11-01")
    assert comp["baja_temporada"].sum() == pytest.approx(1.0, abs=1e-6)
    assert comp["alta_temporada"].sum() == pytest.approx(1.0, abs=1e-6)


def test_calcular_overlap_topn_es_uno_contra_si_mismo(df_interacciones, config):
    fecha = pd.Timestamp("2023-11-15")
    overlap = calcular_overlap_topn(df_interacciones, fecha, fecha, n=5, ventana_dias=30)
    assert overlap == pytest.approx(1.0)


def test_calcular_popularidad_ajustada_respeta_fecha_de_corte(df_interacciones, config):
    """Un `product_id` puede tener compras tanto antes como después del corte
    (eso no es leakage); lo que sí sería leakage es que el CONTEO de
    `compras_ventana_reciente` incluyera alguna posterior al corte. Se
    verifica recalculando ese conteo solo con compras legítimas (antes
    del corte, dentro de la ventana) y comparando contra el resultado."""
    ventana_dias = config["features"]["ventana_dias_popularidad"]
    fecha_corte = pd.Timestamp("2023-11-01")
    popularidad = calcular_popularidad_ajustada(df_interacciones, fecha_corte, config)

    compras_legitimas = df_interacciones[
        (df_interacciones["evento"] == "purchase")
        & (df_interacciones["fecha"] >= fecha_corte - pd.Timedelta(days=ventana_dias))
        & (df_interacciones["fecha"] < fecha_corte)
    ]
    conteo_esperado = (
        compras_legitimas.groupby(["categoria", "product_id"]).size().rename("compras_ventana_reciente")
    )

    comparacion = popularidad.set_index(["categoria", "product_id"])["compras_ventana_reciente"]
    pd.testing.assert_series_equal(
        comparacion.sort_index(), conteo_esperado.sort_index(), check_names=False
    )


def test_calcular_afinidad_historica_respeta_fecha_de_corte(df_interacciones):
    fecha_corte = pd.Timestamp("2023-11-01")
    afinidad = calcular_afinidad_historica(df_interacciones, fecha_corte)
    compras_antes = df_interacciones[
        (df_interacciones["evento"] == "purchase") & (df_interacciones["fecha"] < fecha_corte)
    ]
    pares_legitimos = set(zip(compras_antes["user_id"], compras_antes["categoria"]))
    pares_en_afinidad = set(zip(afinidad["user_id"], afinidad["categoria"]))
    assert pares_en_afinidad <= pares_legitimos
