from pydantic import BaseModel

class LikeCreate(BaseModel):
    id : int
    
class LikeOut(BaseModel):
    id : int
    user_id : int
    post_id : int
    
    class config:
        from_attribute = True