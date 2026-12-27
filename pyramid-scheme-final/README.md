# Pyramid Scheme (Final Project)

The midterm social media app with a FastAPI backend.

## Folders
    index.html          home page
    pages/              login, signup, feed, profile, privacy, about
    src/css, src/js     style and JavaScript
    assets/img          logo
    backend/app/        main, database, models, schemas, security, deps
    backend/app/routers auth, users, posts

## How to run
    cd backend
    pip install -r requirements.txt
    python -m uvicorn app.main:app --reload

- App: http://127.0.0.1:8000
- API docs: http://127.0.0.1:8000/docs

## Authentication
Sign up, then log in to get a JWT (valid for 1 hour). Passwords are hashed with bcrypt.

## Authorization
The feed, posting and liking need a login. Only the owner can delete a post (403 otherwise).

## Endpoints
| Method | Path | Login |
|---|---|---|
| POST | /api/auth/signup | No |
| POST | /api/auth/login | No |
| GET | /api/users/me | Yes |
| GET | /api/users/count | No |
| GET, POST | /api/posts | Yes |
| POST | /api/posts/{id}/like | Yes |
| DELETE | /api/posts/{id} | Owner only |
