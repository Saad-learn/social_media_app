from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException
from jose import jwt
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.user_model import User
# from app.core.security import SECRET_KEY, ALGORITHM

pwd_context = CryptContext(schemes = ["bcrypt"], deprecated = "auto")

SECRET_KEY = "saadkhan"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def hash_password(password : str):
    return pwd_context.hash(password)

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

def create_accesss_token(data : dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes = 60)
    to_encode.update = {"exp" : expire}
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algotithm = ALGORITHM)
    
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(token: str, db: Session = Depends(get_db)):
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    user = db.query(User).filter(User.id == payload.get("user_id")).first()
    if not user:
        raise HTTPException(status_code=401)
    return user
    