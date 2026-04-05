from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

engine = create_engine("sqlite:///./Attandance.db", connect_args={"check_same_thread": False})

DATABASE_URL = "sqlite:///./Attandance.db"

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db  
    finally:
        db.close