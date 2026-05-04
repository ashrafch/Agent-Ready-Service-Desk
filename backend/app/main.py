from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import create_db_and_tables
from app.routes import agent, approvals, audit, customers, health, interventions, machines
from app.seed import seed_demo_data

app = FastAPI(title=settings.app_name, version=settings.app_version)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    create_db_and_tables()
    seed_demo_data()


app.include_router(health.router)
app.include_router(customers.router)
app.include_router(machines.router)
app.include_router(interventions.router)
app.include_router(approvals.router)
app.include_router(audit.router)
app.include_router(agent.router)
