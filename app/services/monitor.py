import json, os
from utils.schema_diff import compare_schemas
from core.logger import get_logger

logger = get_logger(__name__)

class MonitorService:
    TARGET_PATH = "/app/dbt_project/target"

    @staticmethod
    def get_test_results():
        path = os.path.join(MonitorService.TARGET_PATH, "run_results.json")
        if not os.path.exists(path):
            return {"error": "Test results not found"}
        with open(path) as f:
            data = json.load(f)
        failed = [r for r in data["results"] if r["status"] != "success"]
        if failed:
            logger.warning(f"DBT test failures detected: {len(failed)}")
        return {"failed_tests": len(failed)}

    @staticmethod
    def detect_schema_changes():
        new = os.path.join(MonitorService.TARGET_PATH, "schema.json")
        old = os.path.join(MonitorService.TARGET_PATH, "schema_old.json")
        changes = compare_schemas(old, new)
        if changes:
            logger.warning(f"Schema changes detected: {changes}")
        return {"changes": changes}
