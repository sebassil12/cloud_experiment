from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy import insert
from models import Base, Property
import os

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://devynix:devynix_pass@db:5432/devynix_db")

def get_engine():
    return create_engine(DATABASE_URL)

def init_db(engine):
    Base.metadata.create_all(engine)

def batch_save(records: list[dict], engine):
    """
    Batch inserts records into the database.
    """
    if not records:
        return

    with Session(engine) as session:
        session.execute(
            insert(Property),
            records
        )
        session.commit()
