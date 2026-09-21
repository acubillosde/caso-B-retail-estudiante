"""CLI del proyecto analítico del Caso B -- el mismo punto de entrada que usa el DAG.

Uso:
    pip install -e .
    python cli.py cargar
    python cli.py entrenar --fecha-corte 2023-11-01 --registrar
    python cli.py validar --fecha-corte 2023-11-01
    python cli.py monitorear-drift
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional

import pandas as pd
import typer

from retail.config import RUTA_CONFIG_DEFAULT, cargar_config
from retail.data.loader import cargar_interacciones
from retail.models.train import entrenar as entrenar_modelo
from retail.monitoring.drift import evaluar_drift_historico
from retail.validation.checks import estimar_costo_pipeline, verificar_sin_leakage_temporal

app = typer.Typer(help=__doc__)


@app.command()
def cargar(config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config")) -> None:
    """Lee `curated_retail.interacciones_features` y muestra un resumen."""
    config = cargar_config(config_path)
    df = cargar_interacciones(config)
    typer.echo(f"{len(df)} interacciones -- {df['fecha'].min().date()} a {df['fecha'].max().date()}")
    typer.echo(f"Usuarios únicos: {df['user_id'].nunique()}, productos únicos: {df['product_id'].nunique()}")


@app.command()
def entrenar(
    fecha_corte: str = typer.Option(..., help="YYYY-MM-DD -- solo compras anteriores a esta fecha se usan"),
    tracking_uri: Optional[str] = typer.Option(None),
    registrar: bool = typer.Option(False),
    config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config"),
) -> dict:
    """Materializa popularidad ajustada + afinidad histórica y las loguea en MLflow."""
    config = cargar_config(config_path)
    resumen = entrenar_modelo(config, fecha_corte=fecha_corte, tracking_uri=tracking_uri, registrar=registrar)
    resumen_serializable = {"run_id": resumen["run_id"], "metricas": resumen["metricas"]}
    typer.echo(resumen_serializable)
    return resumen_serializable


@app.command()
def validar(
    fecha_corte: str = typer.Option(...),
    config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config"),
) -> dict:
    """Corre el chequeo anti-leakage y estima el costo de pipeline (Estrategia B vs. C)."""
    from retail.features.build_features import calcular_afinidad_historica, calcular_popularidad_ajustada

    config = cargar_config(config_path)
    fecha_corte_ts = pd.Timestamp(fecha_corte)
    data = cargar_interacciones(config)

    popularidad = calcular_popularidad_ajustada(data, fecha_corte_ts, config)
    afinidad = calcular_afinidad_historica(data, fecha_corte_ts)
    verificar_sin_leakage_temporal(popularidad, afinidad, data, fecha_corte_ts)
    typer.echo("OK: sin leakage temporal en popularidad ni afinidad.")

    historico_drift = evaluar_drift_historico(data, config)
    frecuencia_anual = int(historico_drift["alerta_disparada"].sum())
    resultado_costo = estimar_costo_pipeline(frecuencia_anual, config)
    typer.echo(f"El umbral de overlap se habría cruzado {frecuencia_anual} veces en el histórico disponible.")
    typer.echo(f"Estimación de costo: {resultado_costo}")

    resultado = {"sin_leakage": True, **resultado_costo}
    typer.echo(f"Validación completa: {resultado}")
    return resultado


@app.command("monitorear-drift")
def monitorear_drift(config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config")) -> dict:
    """Corre el overlap top-N semanal sobre todo el histórico disponible."""
    config = cargar_config(config_path)
    data = cargar_interacciones(config)
    historico = evaluar_drift_historico(data, config)

    resumen = {
        "semanas_evaluadas": len(historico),
        "semanas_con_alerta": int(historico["alerta_disparada"].sum()),
        "overlap_promedio": float(historico["overlap_topn"].mean()),
    }
    typer.echo(resumen)
    return resumen


if __name__ == "__main__":
    app()
