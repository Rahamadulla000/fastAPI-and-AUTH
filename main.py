from fastapi import FastAPI
from database import engine
from fastapi.middleware.cors import CORSMiddleware
import models
from router import list

app=FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(list.router,prefix="/v1")

app.add_middleware (
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)