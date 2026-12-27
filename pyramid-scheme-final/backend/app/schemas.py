# What the user is allowed to send
from pydantic import BaseModel, Field


class Signup(BaseModel):
    username: str = Field(min_length=3, max_length=24)
    password: str = Field(min_length=6, max_length=50)
    bio: str = Field("", max_length=100)


class NewPost(BaseModel):
    text: str = Field(min_length=1, max_length=280)
