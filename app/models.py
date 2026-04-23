from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from .database import Base

class Log(Base):
    __tablename__ = "logs"
    id = Column(Integer, primary_key=True)
    message = Column(String)
    level = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)

class Health(Base):
    __tablename__ = "health"
    id = Column(Integer, primary_key=True)
    service = Column(String)
    status = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
