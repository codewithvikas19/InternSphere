from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey
from backend.database import Base
class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)

    role = Column(String(20), nullable=False, default="intern")

    department_id = Column(Integer, ForeignKey("departments.id"), nullable=True)

    joining_date = Column(Date, nullable=True)
    internship_duration = Column(String(50), nullable=True)

    is_active = Column(Boolean, default=True)    