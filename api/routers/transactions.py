from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.models import Transaction, SessionLocal, User
from pydantic import BaseModel
from datetime import date
from api.auth import get_current_user
import joblib
import os

router = APIRouter(prefix="/transactions", tags=["transactions"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class TransactionCreate(BaseModel):
    date: date
    description: str
    amount: float
    payment_method: str
    is_income: bool = False

@router.get("/")
def get_transactions(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Transaction).filter(Transaction.user_id == current_user.id).all()

@router.post("/")
def create_transaction(txn: TransactionCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Auto-categorization logic
    category = "Others"
    if not txn.is_income:
        if os.path.exists('models/categorizer_model.pkl') and os.path.exists('models/tfidf_vectorizer.pkl'):
            model = joblib.load('models/categorizer_model.pkl')
            tfidf = joblib.load('models/tfidf_vectorizer.pkl')
            le_cat = joblib.load('models/category_encoder.pkl')
            
            X_tfidf = tfidf.transform([txn.description])
            cat_idx = model.predict(X_tfidf)[0]
            category = le_cat.inverse_transform([cat_idx])[0]
    else:
        category = "Income"
        
    db_txn = Transaction(
        date=txn.date,
        description=txn.description,
        category=category,
        amount=txn.amount,
        payment_method=txn.payment_method,
        is_income=txn.is_income,
        user_id=current_user.id
    )
    db.add(db_txn)
    db.commit()
    db.refresh(db_txn)
    return db_txn

@router.delete("/{txn_id}")
def delete_transaction(txn_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_txn = db.query(Transaction).filter(Transaction.id == txn_id, Transaction.user_id == current_user.id).first()
    if not db_txn:
        raise HTTPException(status_code=404, detail="Transaction not found or unauthorized")
    db.delete(db_txn)
    db.commit()
    return {"detail": "Deleted"}
