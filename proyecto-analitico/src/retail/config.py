"""Carga de `config/config.yaml` -- único punto de entrada a la configuración."""
from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

RUTA_CONFIG_DEFAULT = Path(__file__).resolve().parents[2] / "config" / "config.yaml"


def cargar_config(ruta: str | Path = RUTA_CONFIG_DEFAULT) -> dict[str, Any]:
    ruta = Path(ruta)
    if not ruta.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo de configuración en {ruta}. "
            "Ver config/config.yaml en la raíz de este proyecto."
        )
    with open(ruta, encoding="utf-8") as f:
        return yaml.safe_load(f)
