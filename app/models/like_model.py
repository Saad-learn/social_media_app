from app.database import Base
from sqlalchemy import Column, String, ForeignKey, Integer

class Like(Base):
    __tablename__ = 'likes'
    
    id = Column(Integer, primary_key = True)
    user_id = Column(Integer, ForeignKey('users.id'))
    post_id = Column(Integer, ForeignKey('posts.id'))