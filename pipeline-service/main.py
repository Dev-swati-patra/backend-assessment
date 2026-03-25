from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import database
from models.customer import Customer
from services.ingestion import run_ingestion

app = FastAPI()

# Create tables
Customer.metadata.create_all(bind=database.engine)

@app.post("/api/ingest")
def ingest_data():
    try:
        load_info = run_ingestion()
        return {"status": "success", "load_info": str(load_info)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10, db: Session = Depends(database.get_db)):
    offset = (page - 1) * limit
    results = db.query(Customer).offset(offset).limit(limit).all()
    total = db.query(Customer).count()
    return {
        "data": results,
        "total": total,
        "page": page,
        "limit": limit
    }

@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str, db: Session = Depends(database.get_db)):
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer
