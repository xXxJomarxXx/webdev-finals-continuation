from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from ..database import get_session
from ..deps import get_current_user
from ..models import User

router = APIRouter(prefix="/api/users", tags=["Users"])


@router.get("/me")
def me(user: User = Depends(get_current_user)):
    return {"username": user.username, "bio": user.bio}


@router.get("/count")
def count(session: Session = Depends(get_session)):
    return {"users": len(session.exec(select(User)).all())}
