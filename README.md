# Production System Deployment & Monitoring Tool
A backend application to monitor system health, logs, alerts, and reports using FastAPI.

## Features
- Track service health and uptime
- Store logs (info, error, etc.)
- Generate system reports
- Trigger alerts based on error threshold

## Tech Stack
- Python
- FastAPI
- SQLite
- SQLAlchemy

## Project Structure
monitoring_system/
│── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── dependencies.py
│   ├── routers/
│       ├── health.py
│       ├── logs.py
│       ├── alert.py
│       ├── report.py
│
│── requirements.txt
│── README.md

## Run Project
pip install -r requirements.txt
python -m uvicorn app.main:app --reload