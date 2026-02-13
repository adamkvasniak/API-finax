from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db

router = APIRouter()


@router.get("/health", tags=["health"], summary="Service health check")
def health_check(db: Annotated[Session, Depends(get_db)]) -> dict[str, str]:
    _ = db
    return {"status": "ok"}
