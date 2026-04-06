from fastapi import APIRouter, Depends
from app.schemas.post_schema import PostCreate, PostOut
from app.crud.auth_crud import get_current_user, get_db
from app.crud.post_crud import create_post, get_user_posts

router = APIRouter()

@router.post("/posts", response_model=PostOut)
def create_new_post(post: PostCreate, db = Depends(get_db), user = Depends(get_current_user)):
    return create_post(db, user.id, post.content)

@router.get("/me")
def read_user_posts(db = Depends(get_db), user = Depends(get_current_user)):
    return get_user_posts(db, user.id)