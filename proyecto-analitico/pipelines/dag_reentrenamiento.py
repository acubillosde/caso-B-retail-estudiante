"""DAG de Airflow: data -> features -> train -> validate -> registrar en MLflow.

Mismo principio que los demás DAGs del curso: cada tarea debe llamar a
una función de `cli.py`. Aquí además el DAG debe modelar directamente la
Estrategia C del caso (Sprint 2): reentrenar solo cuando el overlap
top-N cae bajo el umbral, no en cada corrida por cadencia fija.

TODO (estudiante): completa el cuerpo de cada `@task` (la estructura del
DAG -- tasks, dependencias, decoradores, incluida la bifurcación -- ya
está armada, no la cambies). Antes de esto, `src/retail/` debe estar
completamente implementado y sus tests deben pasar.
Montaje en el contenedor: el `docker-compose.yml` de `infra-curso-mlops` monta este repositorio en `/opt/airflow/casos/<caso>` (la variante `estudiante`/`solucion` se elige con `CASO_VARIANTE` en su `.env`). Este repo debe estar en la rama `nivel-2-cicd` o posterior.
"""
from __future__ import annotations

import sys
from datetime import datetime

from airflow.decorators import dag, task

RUTA_PROYECTO_EN_CONTENEDOR = "/opt/airflow/casos/caso-B-retail/proyecto-analitico"
if RUTA_PROYECTO_EN_CONTENEDOR not in sys.path:
    sys.path.insert(0, RUTA_PROYECTO_EN_CONTENEDOR)

TRACKING_URI = "http://mlflow:5000"


@dag(
    dag_id="reentrenamiento_recomendacion_retail",
    description=(
        "Nivel 2/3, Estrategia C: reentrena SOLO si el overlap top-N cayó bajo el "
        "umbral -- no por cadencia fija (Estrategia B). Cada tarea llama a la misma "
        "función que cli.py expone para uso manual."
    ),
    start_date=datetime(2024, 1, 1),
    schedule="@weekly",  # revisa el drift cada semana; solo reentrena si corresponde
    catchup=False,
    tags=["caso-B-retail", "proyecto-analitico"],
)
def reentrenamiento_recomendacion_retail():

    @task
    def monitorear_drift_semanal() -> dict:
        """Reusa `cli.monitorear_drift`."""
        # TODO: importa monitorear_drift (cli) y llámalo.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    @task
    def decidir_si_reentrenar(resultado_drift: dict) -> bool:
        """True si al menos una semana del histórico disparó alerta de drift."""
        # TODO: revisa resultado_drift["semanas_con_alerta"].
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    @task.branch
    def bifurcar(debe_reentrenar: bool) -> str:
        """Debe devolver el task_id de la rama a seguir: "entrenar_y_registrar"
        o "no_reentrenar"."""
        # TODO: decide qué task_id devolver según debe_reentrenar.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    @task
    def entrenar_y_registrar() -> str:
        """Reusa `cli.entrenar` con `registrar=True` y `fecha_corte` de hoy."""
        # TODO: importa entrenar (cli) y date (datetime), llama entrenar con
        # fecha_corte=str(date.today()), tracking_uri=TRACKING_URI,
        # registrar=True, y devuelve un mensaje con el run_id.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    @task
    def no_reentrenar() -> str:
        """Mensaje informativo cuando el overlap está dentro del umbral."""
        # TODO: devuelve un string explicando que no se disparó reentrenamiento.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    resultado_drift = monitorear_drift_semanal()
    debe_reentrenar = decidir_si_reentrenar(resultado_drift)
    bifurcar(debe_reentrenar) >> [entrenar_y_registrar(), no_reentrenar()]


reentrenamiento_recomendacion_retail()
