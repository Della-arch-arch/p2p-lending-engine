# models.py
from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Float, DateTime
from sqlalchemy.orm import relationship
import datetime
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    role = Column(String)  # "borrower" or "investor"
    balance = Column(Float, default=0.0)
    credit_score = Column(Integer, default=650)  # 信用分

    # 关联 Loan 表
    loans = relationship("Loan", back_populates="borrower")

class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    term_months = Column(Integer)
    interest_rate = Column(Float)  # 由风控引擎计算
    status = Column(String, default="PENDING")  # PENDING, FUNDED, PAID
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    borrower_id = Column(Integer, ForeignKey("users.id"))
    borrower = relationship("User", back_populates="loans")