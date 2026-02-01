import os
import time
from typing import Optional

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# Database Configuration
DB_USER = os.getenv("POSTGRES_USER", "user")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "password")
DB_NAME = os.getenv("POSTGRES_DB", "realestate")
DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

# Retry DB connection
engine = None
for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        engine.connect()
        break
    except Exception as e:
        print(f"Waiting for database... ({e})")
        time.sleep(2)

if not engine:
    raise Exception("Could not connect to database")

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Models
class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    price = Column(Float)
    surface = Column(Float)
    location = Column(String)
    price_per_m2 = Column(Float)

# Create tables
Base.metadata.create_all(bind=engine)

# Pydantic Schemas
class PropertyCreate(BaseModel):
    price: float
    surface: float
    location: str

class PropertyResponse(PropertyCreate):
    id: int
    price_per_m2: float

    class Config:
        from_attributes = True

# FastAPI App
app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/ingest", response_model=PropertyResponse)
def ingest_property(prop: PropertyCreate, db: Session = Depends(get_db)):
    if prop.surface <= 0:
        raise HTTPException(status_code=400, detail="Surface must be positive")
    
    price_per_m2 = prop.price / prop.surface
    
    db_prop = Property(
        price=prop.price,
        surface=prop.surface,
        location=prop.location,
        price_per_m2=price_per_m2
    )
    db.add(db_prop)
    db.commit()
    db.refresh(db_prop)
    return db_prop

@app.get("/health")
def health():
    return {"status": "ok"}
