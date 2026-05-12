from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from passlib.context import CryptContext
from fastapi import HTTPException
from datetime import datetime, timezone, timedelta
from fastapi import Depends

SECURITY_KEY ="tindeptrai"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/login")

def create_new_token(data : dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes= ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode["exp"] = expire
    return jwt.encode(to_encode, SECURITY_KEY, algorithm= ALGORITHM)


def verify_token(token : str):
    try:
        payload = jwt.decode(token, SECURITY_KEY, algorithms= [ALGORITHM])
        user_id = payload.get("user_id")
        if user_id is None:
            raise HTTPException(401, "Token không hợp lệ")
        return payload
    except JWTError:
        raise HTTPException(401, "Token không hợp lệ")

def get_current_user(token : str = Depends(oauth2_scheme)):
    payload = verify_token(token)
    return payload

def require_admin(current_user= Depends(get_current_user)):
    if current_user.get("role") != "admin":
        raise HTTPException(403, "Bạn không có quyền")
    return current_user