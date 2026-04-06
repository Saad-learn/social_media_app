from pydantic import BaseModel

class FollowCreate(BaseModel):
    id : int
    
class FollowOut(BaseModel):
    id : int
    follower_id : int
    following_id : int
    
    class config:
        from_attribute = True