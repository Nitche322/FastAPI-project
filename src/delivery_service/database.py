from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "postgresql+psycopg2://delivery_user:delivery_pass@localhost:5432/delivery_service"

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "client_encoding": "utf8"
    }
)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()