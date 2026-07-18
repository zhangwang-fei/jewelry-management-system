from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import jwt
from database import get_db
from models.user import User
from models.store import Store
from middleware.auth import get_current_user
from schemas.auth import LoginRequest, TokenResponse
from config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

router = APIRouter(prefix="/api/auth", tags=["认证"])
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


def create_token(user_id: int) -> str:
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    return jwt.encode({"sub": str(user_id), "exp": expire}, SECRET_KEY, algorithm=ALGORITHM)


@router.post("/login")
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == req.username).first()
    if not user or not pwd_context.verify(req.password, user.password_hash):
        raise HTTPException(status_code=401, detail="用户名或密码错误")

    store_name = None
    if user.store_id:
        store = db.query(Store).filter(Store.id == user.store_id).first()
        if store:
            store_name = store.name

    return TokenResponse(
        access_token=create_token(user.id),
        user={
            "id": user.id, "username": user.username, "name": user.name,
            "avatar": user.avatar, "role": user.role, "store_id": user.store_id,
            "store_name": store_name,
        },
    )


@router.get("/me")
def me(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    store_name = None
    if user.store_id:
        store = db.query(Store).filter(Store.id == user.store_id).first()
        if store:
            store_name = store.name
    return {
        "id": user.id, "username": user.username, "name": user.name,
        "avatar": user.avatar, "role": user.role, "store_id": user.store_id,
        "store_name": store_name,
    }
