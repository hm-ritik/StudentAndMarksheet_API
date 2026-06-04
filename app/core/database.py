import os
from dotenv import load_dotenv
from sqlalchemy.orm import sessionmaker , declarative_base
from sqlalchemy import create_engine

load_dotenv()

Database=os.getenv("DATABASE_URL")


engine=create_engine(Database , connect_args={"check_same_thread": False})
SessionLocal=sessionmaker(bind=engine , autocommit=False , autoflush=False)
Base=declarative_base()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
            
