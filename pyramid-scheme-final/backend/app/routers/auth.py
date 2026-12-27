from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session

from ..database import get_session
from ..models import User
from ..schemas import Signup
from ..security import check_password, create_token, hash_password

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/signup")
def signup(data: Signup, session: Session = Depends(get_session)):
    username = data.username.strip().lower()
    if session.get(User, username):
        raise HTTPException(400, "Username already taken")
    session.add(User(username=username, bio=data.bio, password=hash_password(data.password)))
    session.commit()
    return {"message": "Account created"}


@router.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends(), session: Session = Depends(get_session)):
    user = session.get(User, form.username.strip().lower())
    if not user or not check_password(form.password, user.password):
        raise HTTPException(401, "Wrong username or password")
    return {"access_token": create_token(user.username), "token_type": "bearer"}
