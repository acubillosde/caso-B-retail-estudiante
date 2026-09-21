"""Paquete analítico del Caso B -- Kivo (recomendación de productos y drift de catálogo).

A diferencia de banca/fintech/salud, este caso no entrena un
clasificador: el "modelo" es una tabla de popularidad ajustada
(Estrategia A) y una tabla de afinidad histórica por categoría
(Estrategia B, proxy de collaborative filtering) -- ambas
materializadas, versionadas en MLflow, y consumidas igual por
`cli.py`/el DAG/el notebook.

Ver `README.md` para el mapeo de cada submódulo al nivel de madurez de
`02-modelos-madurez/modelo-madurez-mlops.md`.
"""

__version__ = "0.1.0"
