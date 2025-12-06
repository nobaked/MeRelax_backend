# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import exercise
from app.database import engine, get_db, SessionLocal
from app import models, crud

models.Base.metadata.create_all(bind=engine)

# Initialize data
db = SessionLocal()
crud.init_db(db)
db.close()

app = FastAPI(title="Merelax API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(exercise.router, prefix="/api", tags=["exercise"])

@app.get("/")
def read_root():
    return {"message": "Merelax API"}
