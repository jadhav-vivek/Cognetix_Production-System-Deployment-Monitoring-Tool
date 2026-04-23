from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..models import Log
from ..dependencies import get_db

router = APIRouter(prefix="/alerts", tags=["Alerts"])

@router.get("/")
def check_alerts(db: Session = Depends(get_db)):
    error_count = db.query(Log).filter(Log.level == "ERROR").count()
    if error_count > 5:
        return {"alert": "High error rate detected"}
    return {"status": "System normal"}
