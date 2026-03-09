"""Test database connection and operations directly"""
from database.models import SessionLocal, User, Transaction, init_db
from api.auth import get_password_hash
from datetime import date

print("Testing database...")

# Initialize DB
init_db()
print("✓ Database initialized")

# Create session
db = SessionLocal()

# Check if user exists
user = db.query(User).filter(User.username == "leo2004").first()
if user:
    print(f"✓ Found user: {user.username} (ID: {user.id})")
else:
    print("✗ User not found!")
    db.close()
    exit(1)

# Try to create a transaction directly
print("\nAttempting to create transaction...")
try:
    new_txn = Transaction(
        date=date(2026, 3, 9),
        description="Test Rent",
        category="Income",
        amount=50000.0,
        payment_method="Cash",
        is_income=True,
        user_id=user.id
    )
    db.add(new_txn)
    db.commit()
    db.refresh(new_txn)
    print(f"✓ Transaction created successfully! ID: {new_txn.id}")
    
    # Fetch it back
    txns = db.query(Transaction).filter(Transaction.user_id == user.id).all()
    print(f"✓ Total transactions for user: {len(txns)}")
    
    for txn in txns:
        print(f"   - {txn.date}: {txn.description} - ₹{txn.amount} ({txn.category})")
        
except Exception as e:
    print(f"✗ Error creating transaction: {e}")
    import traceback
    traceback.print_exc()
finally:
    db.close()

print("\nDatabase test complete!")
