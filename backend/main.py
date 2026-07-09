"""
main.py
-------
FastAPI backend for Scheme Sahayak.

Exposes a REST API that the React frontend calls:
  GET  /api/schemes      -> list all schemes in the database
  POST /api/match        -> given a user's details, return matching schemes
  GET  /api/health       -> simple check to confirm the server is running

Run with: uvicorn main:app --reload
"""

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import or_
from pydantic import BaseModel

from database import get_db
from models import Scheme

app = FastAPI(title="Scheme Sahayak API")

# Allow the React frontend (running on a different port) to call this API.
# In production you'd restrict this to your actual frontend's domain.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class UserProfile(BaseModel):
    age: int
    occupation: str
    income: int
    gender: str
    state: str = "any"


class SchemeOut(BaseModel):
    id: int
    scheme_name: str
    category: str
    description: str
    benefit: str
    apply_link: str

    class Config:
        from_attributes = True


@app.get("/api/health")
def health_check():
    return {"status": "ok", "message": "Scheme Sahayak API is running"}


@app.get("/api/schemes", response_model=list[SchemeOut])
def get_all_schemes(db: Session = Depends(get_db)):
    """Return every scheme in the database (useful for browsing/debugging)."""
    return db.query(Scheme).all()


@app.post("/api/match", response_model=list[SchemeOut])
def match_schemes(profile: UserProfile, db: Session = Depends(get_db)):
    """
    Core matching endpoint.
    Filters schemes in the database based on the user's age, occupation,
    income, gender, and state.
    """
    occupation = profile.occupation.lower().strip()
    gender = profile.gender.lower().strip()
    state = profile.state.lower().strip()

    query = db.query(Scheme).filter(
        Scheme.min_age <= profile.age,
        Scheme.max_age >= profile.age,
        Scheme.max_income >= profile.income,
        or_(Scheme.occupation == "any", Scheme.occupation == occupation),
        or_(Scheme.gender == "any", Scheme.gender == gender),
        or_(Scheme.state == "any", Scheme.state == state),
    )

    return query.all()
