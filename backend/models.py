"""
models.py
---------
Defines the database table structure using SQLAlchemy ORM.
Each Scheme object here maps directly to a row in the 'schemes' table.
"""

from sqlalchemy import Column, Integer, String
from database import Base


class Scheme(Base):
    __tablename__ = "schemes"

    id = Column(Integer, primary_key=True, index=True)
    scheme_name = Column(String, nullable=False)
    category = Column(String)
    min_age = Column(Integer)
    max_age = Column(Integer)
    occupation = Column(String)   # 'any' means open to every occupation
    max_income = Column(Integer)
    gender = Column(String)       # 'any' means open to every gender
    state = Column(String)        # 'any' means a national (not state-specific) scheme
    description = Column(String)
    benefit = Column(String)
    apply_link = Column(String)
