from app.models.follow_model import Follow

def follow_user(db, follower_id, following_id):
    follow = Follow(follower_id = follower_id, following_id = following_id)
    db.add(follow)
    db.commit()
    db.refresh(follow)
    return follow

def get_followers(db, user_id):
    return db.query(Follow).filter(Follow.following_id == user_id).all()

def get_following(db, user_id):
    return db.query(Follow).filter(Follow.follower_id == user_id).all() 