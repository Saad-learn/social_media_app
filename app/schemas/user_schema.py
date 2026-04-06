from pydantic import BaseModel

class UserCreate(BaseModel):
    username : str
    password : str
    email : str
    
class UserOut(BaseModel):
    id : str
    username : str
    
    class config:
        form_attribute = True