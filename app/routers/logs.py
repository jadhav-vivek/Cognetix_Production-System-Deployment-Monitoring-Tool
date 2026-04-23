from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..models import Log
from ..schemas import LogCreate
from ..dependencies import get_db

router = APIRouter(prefix="/logs", tags=["Logs"])

@router.post("/")
def create_log(log: LogCreate, db: Session = Depends(get_db)):
    db.add(Log(**log.dict()))
    db.commit()
    return {"message": "Log added"}

@router.get("/")
def get_logs(db: Session = Depends(get_db)):
    return db.query(Log).all()
