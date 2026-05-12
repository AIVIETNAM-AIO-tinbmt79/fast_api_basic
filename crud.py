from sqlalchemy.orm import Session
from schema import UserCreate,UserResponse, FilmCreate,WatchCreate,WatchResponse, FilmResponse
from models import User, Film, Watch
import hashlib
from passlib.context import CryptContext
from datetime import datetime
from auth import create_new_token
from fastapi import HTTPException, Depends

pwd_context = CryptContext(schemes= ["argon2"], deprecated = "auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

## USER
def create_new_account(db : Session, user : UserCreate):
    if db.query(User).filter(User.username == user.username).first():
        raise HTTPException(401, "Tài khoản đã tồn tại")
    
    hashed_pwd = hash_password(user.password)
    db_user = User(
        username = user.username,
        hashed_password = hashed_pwd,
        role = "user",
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def login_account(db: Session, username : str, password : str):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(404, "Tài khoản không tồn tại")
    
    if not verify_password(password, user.hashed_password):
        return None
    
    return create_new_token(data = {"user_id": user.id ,"sub": username, "role" : user.role})


def create_admin(db : Session, user : UserCreate):
    if db.query(User).filter(User.username == user.username).first():
        raise HTTPException(401, "Tài khoản đã tồn tại")
    
    hashed_pwd = hash_password(user.password)
    db_user = User(
        username = user.username,
        hashed_password = hashed_pwd,
        role = "admin",
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
## FILM
#post
def create_film(db : Session, role : str, film : FilmCreate):
    if role != "admin":
        raise HTTPException(403, "Bạn không có quyền tạo phim")
    
    existing = db.query(Film).filter(
    Film.title == film.title,
    Film.launch == film.launch
).first()

    if existing:
        raise HTTPException(400, "Phim đã tồn tại")
    
    db_film = Film(
        title = film.title,
        launch = film.launch,
        view = 0
    )
    db.add(db_film)
    db.commit()
    db.refresh(db_film)
    return db_film

#get
def list_film(db : Session):
    return db.query(Film).all()

## WATCH
def watch_action(db : Session, user_id : int, film_id : int, watch : WatchCreate):
    film = db.query(Film).filter(Film.id == film_id).first()
    if film:
        film.view += 1
    else: 
        raise HTTPException(404, "Không tồn tại film")
    
    db_watch = Watch(
        user_id = user_id,
        film_id = film_id,
        watched_at = datetime.now()
    )   

    db.add(db_watch)
    db.commit()
    db.refresh(db_watch)
    return db_watch
        


