from app.database import Base
from sqlalchemy import Column, String, Integer, ForeignKey

class Follow(Base):
    __tablename__ = 'follows'
    
    id = Column(Integer, primary_key = True)
    follower_id = Column(Integer, ForeignKey('users.id'))
    following_id = Column(Integer, ForeignKey('users.id'))