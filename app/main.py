from fastapi import FastAPI
from app.model.table import Base , engine

from app.router import api

app=FastAPI()
app.include_router(api.router)


@app.get("/health")


def check():
    return{
        "Message":"FastApi Server Is Running"
    }
Base.metadata.create_all(bind=engine)
