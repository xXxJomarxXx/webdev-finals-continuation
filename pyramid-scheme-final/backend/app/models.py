# Database tables
from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
    username: str = Field(primary_key=True)
    bio: str = ""
    password: str   # hashed


class Post(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    username: str
    text: str
    created: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class Like(SQLModel, table=True):
    post_id: int = Field(primary_key=True)
    username: str = Field(primary_key=True)
