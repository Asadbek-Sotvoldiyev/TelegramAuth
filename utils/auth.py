from app.settings import settings
from datetime import timedelta, datetime

from jose import jwt

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow()+timedelta(minutes=settings.DEFAULT_TOKEN_EXPIRE_MINUT)
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, key=settings.SECRET_KEY, algorithm=settings.ALGORITHM)