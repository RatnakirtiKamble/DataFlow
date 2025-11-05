import requests
from core.logger import get_logger

logger = get_logger(__name__)

class AirflowService:
    BASE_URL = "http://airflow-webserver:8080/api/v1"
    AUTH = ("airflow", "airflow")

    @staticmethod
    def trigger_dag(dag_id: str):
        try:
            response = requests.post(
                f"{AirflowService.BASE_URL}/dags/{dag_id}/dagRuns",
                auth=AirflowService.AUTH, json={"conf": {}}
            )
            response.raise_for_status()
            logger.info(f"DAG {dag_id} triggered successfully")
            return response.json()
        except Exception as e:
            logger.error(f"Error triggering DAG {dag_id}: {e}")
            return {"error": str(e)}

    @staticmethod
    def get_dag_status(dag_id: str):
        response = requests.get(
            f"{AirflowService.BASE_URL}/dags/{dag_id}/dagRuns",
            auth=AirflowService.AUTH
        )
        if response.status_code != 200:
            return {"error": "Failed to fetch DAG status"}
        return response.json()
