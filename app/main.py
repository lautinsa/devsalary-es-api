from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import engine, SessionLocal
from app.models import Base, Job
from pydantic import BaseModel
from datetime import date

app = FastAPI(title="DevSalary ES API")

Base.metadata.create_all(bind=engine)

# -------------------------
# DB Dependency
# -------------------------

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------------------------
# Schema
# -------------------------

class JobCreate(BaseModel):
    title: str
    company: str
    city: str
    remote: bool
    salary_min: int
    salary_max: int
    salary_currency: str
    seniority: str
    role_category: str
    tech_stack: str
    published_date: date

# -------------------------
# Routes
# -------------------------

@app.get("/health")
def health():
    return {"status": "DevSalary ES running"}

@app.post("/jobs")
def create_job(job: JobCreate, db: Session = Depends(get_db)):
    db_job = Job(**job.dict())
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job

from sqlalchemy import func

@app.get("/salary/average")
def average_salary(db: Session = Depends(get_db)):
    result = db.query(
        func.avg(Job.salary_min).label("avg_min"),
        func.avg(Job.salary_max).label("avg_max")
    ).first()

    return {
        "average_salary_min": round(result.avg_min or 0, 2),
        "average_salary_max": round(result.avg_max or 0, 2)
    }
    
@app.get("/salary/by-city")
def average_salary_by_city(db: Session = Depends(get_db)):
    results = db.query(
        Job.city,
        func.avg(Job.salary_min).label("avg_min"),
        func.avg(Job.salary_max).label("avg_max")
    ).group_by(Job.city).all()

    return [
        {
            "city": r.city,
            "average_salary_min": round(r.avg_min or 0, 2),
            "average_salary_max": round(r.avg_max or 0, 2)
        }
        for r in results
    ]   
    
@app.get("/salary/by-seniority")
def average_salary_by_seniority(db: Session = Depends(get_db)):
    results = db.query(
        Job.seniority,
        func.avg(Job.salary_min).label("avg_min"),
        func.avg(Job.salary_max).label("avg_max")
    ).group_by(Job.seniority).all()

    return [
        {
            "seniority": r.seniority,
            "average_salary_min": round(r.avg_min or 0, 2),
            "average_salary_max": round(r.avg_max or 0, 2)
        }
        for r in results
    ]