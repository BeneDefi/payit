from sqlalchemy import Integer, Column, String, DateTime, Enum
from sqlalchemy.orm import DeclarativeBase

class User(Base):
    __tablename__='users'

    id=Column(Integer, Primary_Key=True, nullable=False, index=True)
    name=Column(String(50), nullable=False)
    phone=Column(String(11), unique=True, nullable=False)
    email=Column(String(100), unique=True, nullable=False, index=True)
    password=Column(String(100), nullable=False)
    gender=Column(Enum('M', 'F'), nullable=False)
    category=Column(Enum('buyer', 'farmer'), nullable=False)
    location=Column(String(255), nullable=False)    
    created_at=Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at=Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
