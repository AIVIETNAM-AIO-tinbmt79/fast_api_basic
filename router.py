from fastapi import APIRouter

user_router = APIRouter(prefix= "/users", tags=["Users"])

film_router = APIRouter(prefix= "/films", tags= ["Films"])

watch_router = APIRouter(prefix= "/watches", tags = ["Watches"])
