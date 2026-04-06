from fastapi import APIRouter, Depends
from app.crud.like_crud import like_post, get_like
from app.crud.auth_crud import get_current_user, get_db

router = APIRouter()

@router.post("/like/{post_id}")
def like_post(post_id: int, db=Depends(get_db), user = Depends(get_current_user)):
    return create_like(db, user.id, post_id)