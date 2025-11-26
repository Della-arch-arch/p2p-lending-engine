# main.py
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
import database
import risk_engine

# 初始化数据库表
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="P2P Lending Core System", description="FinTech Microservice Demo")

# 1. 用户注册接口
@app.post("/users/", response_model=schemas.UserResponse, tags=["User Management"])
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    # 检查用户名是否存在
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    # 创建新用户，初始资金送10000方便测试
    new_user = models.User(
        username=user.username,
        role=user.role,
        credit_score=user.credit_score,
        balance=10000.0 
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# 2. 查询所有用户
@app.get("/users/", response_model=List[schemas.UserResponse], tags=["User Management"])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    users = db.query(models.User).offset(skip).limit(limit).all()
    return users

# 3. 申请贷款 (核心业务 - 触发风控)
@app.post("/loans/apply", response_model=schemas.LoanResponse, tags=["Loan Processing"])
def apply_for_loan(loan: schemas.LoanCreate, db: Session = Depends(database.get_db)):
    # 查找借款人
    borrower = db.query(models.User).filter(models.User.id == loan.borrower_id).first()
    if not borrower:
        raise HTTPException(status_code=404, detail="Borrower not found")
    if borrower.role != "borrower":
        raise HTTPException(status_code=400, detail="User is not a borrower")

    # 调用风控引擎计算利率
    calculated_rate = risk_engine.calculate_interest_rate(borrower.credit_score, loan.amount)

    # 创建借款订单
    new_loan = models.Loan(
        amount=loan.amount,
        term_months=loan.term_months,
        interest_rate=calculated_rate,
        borrower_id=borrower.id,
        status="PENDING"
    )
    db.add(new_loan)
    db.commit()
    db.refresh(new_loan)
    return new_loan

# 4. 投资人进行投资 (Transaction 模拟)
@app.post("/loans/{loan_id}/invest", tags=["Investment"])
def invest_in_loan(loan_id: int, investor_id: int, db: Session = Depends(database.get_db)):
    # 获取借款单
    loan_obj = db.query(models.Loan).filter(models.Loan.id == loan_id).first()
    if not loan_obj:
        raise HTTPException(status_code=404, detail="Loan not found")
    if loan_obj.status != "PENDING":
        raise HTTPException(status_code=400, detail="Loan is not open for investment")

    # 获取投资人
    investor = db.query(models.User).filter(models.User.id == investor_id).first()
    if not investor:
        raise HTTPException(status_code=404, detail="Investor not found")
    if investor.balance < loan_obj.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    # 执行交易 (原子操作)
    # 1. 扣除投资人余额
    investor.balance -= loan_obj.amount
    # 2. 增加借款人余额
    loan_obj.borrower.balance += loan_obj.amount
    # 3. 更新订单状态
    loan_obj.status = "FUNDED"

    db.commit()
    return {"message": "Investment successful", "loan_status": "FUNDED", "investor_balance": investor.balance}

# 5. 系统健康检查
@app.get("/")
def read_root():
    return {"system": "Hengchang P2P Lending Core", "status": "Online"}