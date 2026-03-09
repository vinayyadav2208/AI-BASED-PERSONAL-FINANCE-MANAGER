from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from api.auth import get_current_user
from database.models import Transaction, SessionLocal, User
from sqlalchemy import func
import pandas as pd

router = APIRouter(prefix="/analytics", tags=["analytics"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/summary")
def get_summary(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    income = db.query(func.sum(Transaction.amount)).filter(Transaction.is_income == True, Transaction.user_id == current_user.id).scalar() or 0
    expenses = db.query(func.sum(Transaction.amount)).filter(Transaction.is_income == False, Transaction.user_id == current_user.id).scalar() or 0
    return {
        "total_income": income,
        "total_expenses": expenses,
        "savings": income - expenses,
        "savings_rate": (income - expenses) / income if income > 0 else 0
    }

@router.get("/category-breakdown")
def get_category_breakdown(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    results = db.query(Transaction.category, func.sum(Transaction.amount))\
        .filter(Transaction.is_income == False, Transaction.user_id == current_user.id)\
        .group_by(Transaction.category).all()
    return {cat: amt for cat, amt in results}

@router.get("/monthly-trend")
def get_monthly_trend(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    txns = db.query(Transaction).filter(Transaction.user_id == current_user.id).all()
    if not txns: return []
    df = pd.DataFrame([{ "date": t.date, "amount": t.amount, "is_income": t.is_income } for t in txns])
    df['date'] = pd.to_datetime(df['date'])
    res = df.groupby([df['date'].dt.to_period('M'), 'is_income'])['amount'].sum().unstack(fill_value=0).reset_index()
    res['date'] = res['date'].astype(str)
    return res.to_dict(orient='records')
