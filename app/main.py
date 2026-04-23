from fastapi import FastAPI
from .database import engine
from . import models
from .routers import logs, health, alert, report

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Monitoring System")

app.include_router(logs.router)
app.include_router(health.router)
app.include_router(alert.router)
app.include_router(report.router)
