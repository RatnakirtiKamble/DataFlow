from fastapi import FastAPI
import uvicorn
from contextlib import asynccontextmanager
# Middleware imports
from middleware.cors import setup_cors

# Routes imports
from routes import airflow_router, dbt_router, deployment_router, monitoring_router

# Database imports
from db.db_conn import engine, Base

from core.logger import get_logger

# ====== Server Configuration ======
app = FastAPI(
    title="DataFlow API",
    description="API for managing DataFlow operations including Airflow, DBT, Deployments, and Monitoring.",
    version="1.0.0",
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

setup_cors(app)

app.include_router(airflow_router)
app.include_router(dbt_router)
app.include_router(deployment_router)
app.include_router(monitoring_router)

logger = get_logger(__name__)

@app.get("/health")
async def health_check():
    logger.info("Health check performed")
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)



