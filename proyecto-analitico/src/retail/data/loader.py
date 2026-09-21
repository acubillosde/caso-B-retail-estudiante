"""Conexión a la bodega y lectura de `curated_retail.interacciones_features`.

Se conecta con el rol `data_scientist_retail` (ver
`curso-mlops/infra/gobernanza-accesos.md`) -- a diferencia de banca,
retail no tiene columnas excluidas por sensibilidad demográfica, así que
esta tabla ya trae el join resuelto contra catálogo de producto y
usuario.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

RUTA_ENV_DEFAULT = Path(__file__).resolve().parents[5] / "infra-curso-mlops" / "infra" / "docker" / ".env"


def construir_engine(config: dict[str, Any], ruta_env: str | Path = RUTA_ENV_DEFAULT) -> Engine:
    if Path(ruta_env).exists():
        load_dotenv(ruta_env)
    wh = config["warehouse"]
    host = os.environ.get(wh["host_env"], wh["host_default"])
    port = os.environ.get(wh["port_env"], wh["port_default"])
    db = os.environ.get(wh["db_env"], wh["db_default"])
    password = os.environ.get(wh["password_env"])
    if not password:
        raise RuntimeError(
            f"No se encontró la variable de entorno {wh['password_env']}. "
            f"Revisa que {ruta_env} exista y la defina."
        )
    return create_engine(f"postgresql+psycopg2://{wh['usuario']}:{password}@{host}:{port}/{db}")


def cargar_interacciones(config: dict[str, Any], engine: Engine | None = None) -> pd.DataFrame:
    wh = config["warehouse"]
    engine = engine or construir_engine(config)
    tabla_completa = f"{wh['esquema']}.{wh['tabla']}"
    df = pd.read_sql(f"SELECT * FROM {tabla_completa}", engine, parse_dates=["fecha"])
    if df.empty:
        raise ValueError(
            f"{tabla_completa} está vacía. Revisa que el generador y el ETL de retail "
            "ya hayan corrido (ver README.md de este proyecto)."
        )
    return df
