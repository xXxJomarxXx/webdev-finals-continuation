from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlmodel import SQLModel

from .database import engine
from .routers import auth, posts, users

ROOT = Path(__file__).resolve().parents[2]

SQLModel.metadata.create_all(engine)
app = FastAPI(title="Pyramid Scheme API")
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(posts.router)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(ROOT / "index.html")


for folder in ("pages", "src", "assets"):
    app.mount(f"/{folder}", StaticFiles(directory=ROOT / folder), name=folder)
