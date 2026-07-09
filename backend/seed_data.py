"""
seed_data.py
------------
One-time script that reads schemes.csv and loads it into the SQLite
database. Run this once before starting the server for the first time
(and again anytime you update schemes.csv).

Usage: python seed_data.py
"""

import csv
from database import engine, SessionLocal, Base
from models import Scheme

# Create the schemes table if it doesn't already exist
Base.metadata.create_all(bind=engine)


def seed():
    db = SessionLocal()

    # Clear existing data so re-running this script doesn't create duplicates
    db.query(Scheme).delete()

    with open("schemes.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        count = 0
        for row in reader:
            scheme = Scheme(
                scheme_name=row["scheme_name"],
                category=row["category"],
                min_age=int(row["min_age"]),
                max_age=int(row["max_age"]),
                occupation=row["occupation"],
                max_income=int(row["max_income"]),
                gender=row["gender"],
                state=row["state"],
                description=row["description"],
                benefit=row["benefit"],
                apply_link=row["apply_link"],
            )
            db.add(scheme)
            count += 1

    db.commit()
    db.close()
    print(f"Seeded {count} schemes into the database.")


if __name__ == "__main__":
    seed()
