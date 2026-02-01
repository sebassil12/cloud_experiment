from uuid import UUID
from pydantic import BaseModel, Field
from sqlalchemy import Column, String, Integer, Float
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.dialects.postgresql import UUID as PG_UUID

class Base(DeclarativeBase):
    pass

class Property(Base):
    __tablename__ = 'properties'

    id = Column(PG_UUID(as_uuid=True), primary_key=True)
    price = Column(Float, nullable=False)
    surface_total = Column(Integer, nullable=False)
    surface_covered = Column(Integer, nullable=False)
    location_lat = Column(Float, nullable=False)
    location_lon = Column(Float, nullable=False)
    address_raw = Column(String, nullable=False)
    price_per_m2 = Column(Float, nullable=True)

class PropertyRaw(BaseModel):
    id: UUID
    price: float
    surface_total: int
    surface_covered: int
    location_lat: float
    location_lon: float
    address_raw: str

class PropertyProcessed(PropertyRaw):
    price_per_m2: float
