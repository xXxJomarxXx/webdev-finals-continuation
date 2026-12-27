# Authentication: who is logged in?
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlmodel import Session

from .database import get_session
from .models import User
from .security import read_token

oauth2 = OAuth2PasswordBearer(tokenUrl="/api/auth/login")


def get_current_user(token: str = Depends(oauth2), session: Session = Depends(get_session)):
    try:
        user = session.get(User, read_token(token))
    except jwt.InvalidTokenError:
        user = None
    if not user:
        raise HTTPException(401, "Please log in again")
    return user
