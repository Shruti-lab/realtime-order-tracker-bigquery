from fastapi import FastAPI, Depends
from realtime_order_tracker.core.database import create_db_tables, get_db, DbSession
from realtime_order_tracker.schemas.schemas import Order
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
import os
import sys

app = FastAPI()


@app.on_event("startup")
def on_startup():
    create_db_tables()


# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173","http://frontend:5173"],  # For development, in production specify your frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.post('/ingest-order')
def ingest_order(order: Order, db: Session = Depends(get_db)):
    """Endpoint to ingest an order."""
    created = create_order(db, order)
    return {"message": "Order ingested", "order_id": created.id}




@app.get("/")
def main():
    return {"message":"app is working!"}