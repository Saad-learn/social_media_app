from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.crud.auth_crud import get_current_user, verify_password, create_accesss_token, get_db
from app.schemas.user_schema import UserCreate, UserOut
from app.crud.user_crud import get_user_by_username, create_user

router = APIRouter()

@router.post("/register")
def register(user : UserCreate, db : Session = Depends(get_db)):
    return create_user(db, user)

@router.post("/login")
def login(username:str, password:str , db:Session=Depends(get_db)):
    user = get_user_by_username(db, username)
    if not user:
        return {"error" : "Invalid username or password"}
    if not user or not verify_password(password, user.password):
        return {"error" : "Invalid username or password"}
    token = create_accesss_token({"user_id" : user.id})
    return {"access_token" : token, "token_type" : "bearer"}