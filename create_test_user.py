"""Create a test user for the AI Finance Manager"""
from database.models import SessionLocal, User
from api.auth import get_password_hash

def create_test_user():
    db = SessionLocal()
    
    # Check if test user already exists
    existing_user = db.query(User).filter(User.username == "demo").first()
    if existing_user:
        print("✓ Test user 'demo' already exists!")
        print("  Username: demo")
        print("  Password: demo123")
        db.close()
        return
    
    # Create new test user
    test_user = User(
        username="demo",
        hashed_password=get_password_hash("demo123"),
        full_name="Demo User"
    )
    
    db.add(test_user)
    db.commit()
    print("✓ Test user created successfully!")
    print("  Username: demo")
    print("  Password: demo123")
    print("\nYou can now login to the React app at http://localhost:5173/login")
    db.close()

if __name__ == "__main__":
    create_test_user()
