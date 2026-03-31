from fastapi import FastAPI
from core.database import Base, engine
from routers import tasks

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)

app.include_router(tasks.router)