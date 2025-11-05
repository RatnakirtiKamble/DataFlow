from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from db.db_conn import get_db

router = APIRouter(
    prefix="/monitoring",
    tags=["monitoring"]
)

