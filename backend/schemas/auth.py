from pydantic import BaseModel


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict


class UserInfo(BaseModel):
    id: int
    username: str
    name: str
    avatar: str
    role: str
    store_id: int | None = None
    store_name: str | None = None

    class Config:
        from_attributes = True
