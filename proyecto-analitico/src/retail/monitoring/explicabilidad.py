"""Reporte de explicabilidad de recomendaciones -- sin SHAP, a propósito.

`ModeloRecomendacion` (`models.train`) no es una caja negra: es una
tabla de popularidad y una tabla de afinidad, ambas calculadas con
`groupby`/`sort_values` directos. No hay un vector de features ni una
función de predicción que SHAP pueda explicar -- forzar un wrapper de
SHAP encima de una tabla ya sería, literalmente, explicar un lookup con
una herramienta pensada para modelos de caja negra. La transparencia de
este modelo es su propia explicabilidad: mostrar exactamente qué fila
de qué tabla produjo cada recomendación.

Este módulo genera, para una muestra de usuarios, el "por qué" de cada
recomendación -- el mismo tipo de reporte auditable que
`monitoring/drift.py` complementa desde el ángulo de "¿siguen siendo
válidas las tablas con las que se calculó esto?".
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd

from retail.models.train import ModeloRecomendacion

RUTA_REPORTES = Path(__file__).resolve().parent.parent.parent.parent / "reportes"


def explicar_recomendacion_categoria(
    modelo: ModeloRecomendacion, categoria: str, n: int | None = None
) -> list[dict[str, Any]]:
    """Explica el top-N de una categoría: cada producto, con su conteo de compras.

    Para cada una de las `n` (o `modelo.top_n` si `n` es None) filas de
    `modelo.popularidad` con esa `categoria`, arma un diccionario
    `{"product_id", "categoria", "razon"}` donde `razon` describe la
    posición en el ranking y el conteo de compras que la sustenta -- la
    columna `compras_ventana_reciente` de `modelo.popularidad` (ej.
    "#1 más comprado en 'moda' en la ventana de entrenamiento (42 compras)").
    """
    # TODO: implementa según lo documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def explicar_recomendacion_usuario(
    modelo: ModeloRecomendacion, user_id: str, n: int = 2
) -> list[dict[str, Any]]:
    """Explica las categorías preferidas de un usuario: su propio historial de compras.

    Para las `n` primeras filas de `modelo.afinidad` con ese `user_id`,
    arma un diccionario `{"user_id", "categoria", "razon"}` con la
    posición en el ranking de afinidad histórica y el número de compras
    (columna `n_compras` de `modelo.afinidad`).
    """
    # TODO: implementa según lo documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def generar_reporte(
    modelo: ModeloRecomendacion,
    version_modelo: str,
    catalogo_categorias: list[str],
    usuarios_muestra: list[str],
) -> Path:
    """Genera un reporte en Markdown con la explicación de recomendaciones de muestra.

    Pasos:
    1. Arma el encabezado (versión del modelo, fecha UTC).
    2. Para cada categoría en `catalogo_categorias`: título de sección +
       la lista de `explicar_recomendacion_categoria`.
    3. Para cada usuario en `usuarios_muestra`: título de sección + la
       lista de `explicar_recomendacion_usuario` (si viene vacía, indica
       que no hay historial suficiente).
    4. Guarda el archivo en `RUTA_REPORTES / f"reporte_explicabilidad_{fecha}.md"`
       (crea `RUTA_REPORTES` si no existe) y devuelve la ruta.
    """
    # TODO: implementa los 4 pasos documentados arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
