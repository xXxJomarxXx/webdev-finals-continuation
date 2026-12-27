from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from ..database import get_session
from ..deps import get_current_user
from ..models import Like, Post, User
from ..schemas import NewPost

router = APIRouter(prefix="/api/posts", tags=["Posts"])


def find_post(post_id, session):
    post = session.get(Post, post_id)
    if not post:
        raise HTTPException(404, "Post not found")
    return post


@router.get("")
def feed(user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    result = []
    for post in session.exec(select(Post).order_by(Post.id.desc())).all():
        likes = session.exec(select(Like).where(Like.post_id == post.id)).all()
        liked = any(like.username == user.username for like in likes)
        result.append({**post.model_dump(), "likes": len(likes), "liked": liked})
    return result


@router.post("")
def create_post(data: NewPost, user: User = Depends(get_current_user),
                session: Session = Depends(get_session)):
    session.add(Post(username=user.username, text=data.text))
    session.commit()
    return {"message": "Posted"}


@router.post("/{post_id}/like")
def like_post(post_id: int, user: User = Depends(get_current_user),
              session: Session = Depends(get_session)):
    find_post(post_id, session)
    like = session.get(Like, (post_id, user.username))
    if like:
        session.delete(like)
    else:
        session.add(Like(post_id=post_id, username=user.username))
    session.commit()
    return {"message": "Done"}


# Authorization: you can only delete your own post
@router.delete("/{post_id}")
def delete_post(post_id: int, user: User = Depends(get_current_user),
                session: Session = Depends(get_session)):
    post = find_post(post_id, session)
    if post.username != user.username:
        raise HTTPException(403, "You can only delete your own post")
    for like in session.exec(select(Like).where(Like.post_id == post_id)).all():
        session.delete(like)
    session.delete(post)
    session.commit()
    return {"message": "Deleted"}
