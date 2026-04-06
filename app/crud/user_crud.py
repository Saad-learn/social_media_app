from sqlalchemy.orm import Session
from app.models.user_model import User
from app.crud.auth_crud import hash_password

def create_user(db : Session, user):
    db_user = User(username = user.username, password = hash_password(user.password), email = user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db, username):
    return db.query(User).filter(User.username == username).first()
