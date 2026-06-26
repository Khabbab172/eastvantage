from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


DATABASE_URL = "sqlite:///./address_book.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False}) # create engine

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # create session
Base = declarative_base() # create base class for models

def get_db(): # create session and close it after use
    """
    Returns a generator that yields a database session, and closes it after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()