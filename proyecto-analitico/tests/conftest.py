"""Fixtures compartidas: config real + un DataFrame sintético con la forma
exacta de `curated_retail.interacciones_features`."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from retail.config import cargar_config

CATEGORIAS = ["electronica", "moda", "hogar", "deportes", "libros"]
SEGMENTOS = ["nuevo", "recurrente", "vip"]


@pytest.fixture
def config():
    return cargar_config()


@pytest.fixture
def df_interacciones() -> pd.DataFrame:
    rng = np.random.default_rng(21)
    n = 6000
    fecha = pd.Timestamp("2023-08-01") + pd.to_timedelta(rng.uniform(0, 120 * 24, n), unit="h")
    evento = rng.choice(["view", "cart", "purchase"], n, p=[0.7, 0.2, 0.1])
    categoria = rng.choice(CATEGORIAS, n)
    product_id = [f"{cat[:3].upper()}-{i % 40:03d}" for cat, i in zip(categoria, rng.integers(0, 200, n))]

    return pd.DataFrame(
        {
            "interaction_id": [f"INT-{i:06d}" for i in range(n)],
            "fecha": fecha,
            "user_id": rng.integers(1, 300, n).astype(str),
            "segmento_usuario": rng.choice(SEGMENTOS, n),
            "product_id": product_id,
            "categoria": categoria,
            "evento": evento,
            "precio_final": rng.uniform(10, 500, n).round(2),
            "descuento_aplicado": rng.uniform(0, 0.3, n).round(3),
            "rating": rng.uniform(1, 5, n).round(2),
            "precio_base": rng.uniform(10, 550, n).round(2),
            "rating_promedio_catalogo": rng.uniform(2, 5, n).round(2),
            "ciudad": rng.choice(["Bogotá", "Medellín", "Cali"], n),
        }
    ).sort_values("fecha").reset_index(drop=True)
