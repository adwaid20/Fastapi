from fastapi import FastAPI
from .database import Base, engine
from .routes import tasks

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(tasks.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Task Tracker API "}