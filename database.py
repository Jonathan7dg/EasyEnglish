import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from dotenv import load_dotenv

load_dotenv()

engine = create_engine(os.getenv("database_url"), pool_recycle=3600)
sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class base(DeclarativeBase):
    pass

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

