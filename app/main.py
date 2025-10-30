from fastapi import FastAPI
import uvicorn
from contextlib import asynccontextmanager
# Middleware imports
from app.middleware.cors import setup_cors

# Routes imports
from routes import airflow_router, dbt_router, deployment_router, monitoring_router

# Database imports
from db.db_conn import engine, Base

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


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

