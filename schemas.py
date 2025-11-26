# schemas.py
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# --- User Schemas ---
class UserBase(BaseModel):
    username: str
    role: str  # borrower / investor

class UserCreate(UserBase):
    credit_score: int  # 注册时简单的模拟信用分

class UserResponse(UserBase):
    id: int
    balance: float
    credit_score: int
    class Config:
        from_attributes = True

# --- Loan Schemas ---
class LoanCreate(BaseModel):
    amount: float
    term_months: int
    borrower_id: int

class LoanResponse(BaseModel):
    id: int
    amount: float
    interest_rate: float
    status: str
    created_at: datetime
    borrower_id: int
    class Config:
        from_attributes = True