from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return "hello world"


# after server starts create tables present in models.py
from models import engine, Base
Base.metadata.create_all(bind=engine)

from routers import todo
app.include_router(todo.router, prefix="/todo", tags=["todo"])




    