"""
database.py
-----------
Database connection setup using SQLAlchemy + SQLite.
SQLite stores the data in a single file (schemes.db) - no separate
database server needed, which makes this easy to run on any laptop.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./schemes.db"

# check_same_thread=False is needed because FastAPI can use multiple threads
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """Dependency that provides a database session to each API request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
