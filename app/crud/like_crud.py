from app.models.like_model import Like

def like_post(db, user_id, post_id):
    like = Like(user_id = user_id , post_id = post_id)
    db.add(like)
    db.commit()
    db.refresh(like)
    return like

def get_like(db, like_id):
    return db.query(Like).filter(Like.id == like_id).first()


