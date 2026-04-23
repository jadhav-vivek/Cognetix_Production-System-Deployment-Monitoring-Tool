from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..models import Health
from ..schemas import HealthCreate
from ..dependencies import get_db

router = APIRouter(prefix="/health", tags=["Health"])

@router.post("/")
def update_health(data: HealthCreate, db: Session = Depends(get_db)):
    db.add(Health(**data.dict()))
    db.commit()
    return {"message": "Health updated"}

@router.get("/")
def get_health(db: Session = Depends(get_db)):
    return db.query(Health).all()
