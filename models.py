from sqlalchemy import Integer,UniqueConstraint, String, Column, ForeignKey, DateTime, PrimaryKeyConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func 
from database import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key= True, index = True)
    username = Column(String, nullable = False, unique = True)
    hashed_password = Column(String, nullable= False)
    role = Column(String, nullable= False)
    watches = relationship("Watch", back_populates="user", cascade= "all, delete")
   


class Film(Base):
    __tablename__ = "films"
    id = Column(Integer, primary_key= True, index = True)
    title = Column(String, nullable= False, unique = False)
    launch = Column(DateTime(timezone= True), nullable= False, server_default= func.now())
    view = Column(Integer, default= 0)

    __table_args__ = (
        UniqueConstraint("title", "launch", name="unique_film_title_launch"),
    )

    watches = relationship("Watch", back_populates="film", cascade= "all, delete")


class Watch(Base):
    __tablename__ = "watches"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    film_id = Column(Integer, ForeignKey("films.id"))
    watched_at = Column(DateTime(timezone= True), server_default= func.now())
    

    user = relationship("User", back_populates= "watches")
    film = relationship("Film", back_populates= "watches")
    

