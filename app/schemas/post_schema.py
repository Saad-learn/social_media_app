from pydantic import BaseModel

class PostCreate(BaseModel):
    content : str
    
class PostOut(BaseModel):
    id : int
    content : str
    owner_id : int
    
    class config:
        from_attribute = True