from fastapi import FastAPI
from realtime_order_tracker.core.database import get_db, DbSession
from realtime_order_tracker.models.models import Order
from sqlalchemy.orm import Session

app = FastAPI()



@app.get('/hello')
def hello(name: str = "world"):
    return {"message":"hello there!"}


@app.post('/ingest-order')
def ingest_order(order: Order):
    pass



@app.get("/")
def main():
    return {"message":"app is working!"}