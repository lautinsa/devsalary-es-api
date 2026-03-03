from sqlalchemy import Column, Integer, String, Boolean, Text, Date, TIMESTAMP
from sqlalchemy.sql import func
from app.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255))
    company = Column(String(255))
    city = Column(String(100))
    remote = Column(Boolean)
    salary_min = Column(Integer)
    salary_max = Column(Integer)
    salary_currency = Column(String(10))
    seniority = Column(String(50))
    role_category = Column(String(100))
    tech_stack = Column(Text)
    published_date = Column(Date)
    created_at = Column(TIMESTAMP, server_default=func.now())