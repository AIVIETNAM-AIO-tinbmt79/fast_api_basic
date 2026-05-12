from pydantic import BaseModel
from datetime import datetime

class UserCreate(BaseModel):
    username : str
    password : str

class UserResponse(BaseModel):
    id : int
    username : str
    class Config:
        from_attributes = True


class FilmCreate(BaseModel):
    title : str
    launch: datetime


class FilmResponse(FilmCreate):
    id : int
    view : int = 0
    class Config:
        from_attributes = True

class WatchCreate(BaseModel):
    film_id: int

class WatchResponse(BaseModel):
    user_id: int
    film_id: int
    watched_at: datetime

    class Config:
        from_attributes = True



