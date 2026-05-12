from database import Base, engine, get_db
from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordRequestForm
from router import user_router, watch_router, film_router
from middleware import LoggingMiddleware
from models import User, Watch, Film
from schema import UserCreate,UserResponse, FilmCreate,WatchCreate,WatchResponse, FilmResponse
from auth import create_new_token, get_current_user, verify_token, require_admin
import models 
from fastapi.middleware.cors import CORSMiddleware
from crud import create_film,create_new_account,list_film, login_account,watch_action, create_admin
from sqlalchemy.orm import Session
from datetime import datetime

models.Base.metadata.create_all(bind = engine)
app = FastAPI(title = "Basic Film Management")
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

app.add_middleware(LoggingMiddleware)
##USER

@user_router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    return create_new_account(db, user)


@user_router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    token = login_account(db, form_data.username, form_data.password)

    return {
        "access_token": token,
        "token_type": "bearer"
    }

@user_router.post("/create_admin", response_model=UserResponse)
async def register_admin(user: UserCreate, db: Session = Depends(get_db)):
    return create_admin(db, user)


##FILM
@film_router.post("/", response_model=FilmResponse)
def create(
    film: FilmCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return create_film(db, current_user["role"], film)


@film_router.get("/", response_model=list[FilmResponse])
def get_all(db: Session = Depends(get_db)):
    return list_film(db)


##WATCH

@watch_router.post("/{film_id}")
def watch(
    film_id: int,
    watch : WatchCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    return watch_action(
        db,
        user_id=current_user["user_id"],
        film_id=film_id,
        watch= watch
    )



app.include_router(user_router)
app.include_router(film_router)
app.include_router(watch_router)

