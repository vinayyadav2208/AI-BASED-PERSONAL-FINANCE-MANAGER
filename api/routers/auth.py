from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from api.auth import get_db, get_password_hash, verify_password, create_access_token
from database.models import User
from pydantic import BaseModel

router = APIRouter(prefix="/auth", tags=["auth"])

class UserCreate(BaseModel):
    username: str
    password: str
    full_name: str

class Token(BaseModel):
    access_token: str
    token_type: str

@router.post("/signup", response_model=Token)
def signup(user: UserCreate, db: Session = Depends(get_db)):
    try:
        print(f"DEBUG: Signup attempt for user: {user.username}")
        print(f"DEBUG: Password length: {len(user.password)}")
        
        # Check if user exists
        db_user = db.query(User).filter(User.username == user.username).first()
        if db_user:
            print(f"DEBUG: Username {user.username} already exists")
            raise HTTPException(status_code=400, detail="Username already registered")
        
        # Hash password
        print("DEBUG: Hashing password...")
        hashed = get_password_hash(user.password)
        print("DEBUG: Password hashed successfully")

        # Create user
        print("DEBUG: Creating user in database...")
        new_user = User(
            username=user.username,
            hashed_password=hashed,
            full_name=user.full_name
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        print(f"DEBUG: User {user.username} created successfully with ID {new_user.id}")
        
        # Generate token
        access_token = create_access_token(data={"sub": new_user.username})
        print("DEBUG: Token generated successfully")
        return {"access_token": access_token, "token_type": "bearer"}
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"ERROR in signup: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Signup failed: {str(e)}")

@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}
