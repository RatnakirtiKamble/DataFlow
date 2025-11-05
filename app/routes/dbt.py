from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from db.db_conn import get_db
from services import DbtService

router = APIRouter(
    prefix="/dbt",
    tags=["dbt"]
)

@router.post("/run")
def run_dbt_models():
    return DbtService.run_models()

@router.post("/test")
def test_dbt_models():
    return DbtService.test_models()

@router.get("/lineage")
def get_dbt_lineage():
    return DbtService.get_lineage()