from app.models.post_model import Post

def create_post(db, user_id, content):
    post = Post(content = content, owner_id = user_id)
    db.add(post)
    db.commit()
    db.refresh(post)
    return post

def get_user_posts(db, user_id):
    return db.query(Post).filter(Post.owner_id == user_id).all()
