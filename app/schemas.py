from pydantic import BaseModel

class LogCreate(BaseModel):
    message: str
    level: str

class HealthCreate(BaseModel):
    service: str
    status: str
