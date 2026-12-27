# Passwords and JWT
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

SECRET_KEY = "my-secret-key-for-the-final-project-only"


def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def check_password(password, hashed):
    return bcrypt.checkpw(password.encode()[:72], hashed.encode())


def create_token(username):
    expires = datetime.now(timezone.utc) + timedelta(hours=1)
    return jwt.encode({"sub": username, "exp": expires}, SECRET_KEY, algorithm="HS256")


def read_token(token):
    return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])["sub"]
