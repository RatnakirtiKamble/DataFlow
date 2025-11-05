import subprocess
import json
import os
from fastapi import HTTPException
from config import settings

DBT_PROJECT_PATH = settings.DBT_PROJECT_PATH
class DbtService:
    @staticmethod
    def run_models():
        try:
            result = subprocess.run(
                ["dbt", "run", "--project-dir", DBT_PROJECT_PATH],
                capture_output=True, text=True, check=True
            )
            return {"status": "success", "output": result.stdout}
        except subprocess.CalledProcessError as e:
            raise HTTPException(status_code=500, detail=e.stderr)

    @staticmethod
    def test_models():
        result = subprocess.run(
            ["dbt", "test", "--project-dir", DBT_PROJECT_PATH],
            capture_output=True, text=True
        )
        return {"status": "success", "output": result.stdout}

    @staticmethod
    def get_lineage():
        manifest_path = os.path.join(DBT_PROJECT_PATH, "target", "manifest.json")
        if not os.path.exists(manifest_path):
            raise HTTPException(status_code=404, detail="Manifest not found")
        with open(manifest_path) as f:
            manifest = json.load(f)
        nodes = manifest.get("nodes", {})
        edges = [{"from": n["depends_on"]["nodes"], "to": name} for name, n in nodes.items()]
        return {"nodes": list(nodes.keys()), "edges": edges}
