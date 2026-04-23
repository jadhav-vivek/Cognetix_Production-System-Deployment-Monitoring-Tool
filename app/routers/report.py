from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..models import Log, Health
from ..dependencies import get_db

router = APIRouter(prefix="/report", tags=["Report"])

@router.get("/")
def report(db: Session = Depends(get_db)):
    return {
        "total_logs": db.query(Log).count(),
        "error_logs": db.query(Log).filter(Log.level=="ERROR").count(),
        "services_down": db.query(Health).filter(Health.status=="DOWN").count()
    }
