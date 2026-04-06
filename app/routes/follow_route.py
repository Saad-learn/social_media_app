from fastapi import APIRouter, Depends
from app.crud.follow_crud import follow_user
from app.crud.auth_crud import get_current_user, get_db

router = APIRouter()

@router.post("/follow/{user_id}")
def follow(user_id : int, db=Depends(get_db), user = Depends(get_current_user)):
    return follow_user(db, user.id, user_id)