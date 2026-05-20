from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError

from database.connection import SessionLocal
from database.models import User
from database.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Authentication"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/register")
def register(payload: dict, db=Depends(get_db)):

    existing = db.query(User).filter(User.username == payload["username"]).first()

    if existing:
        raise HTTPException(400, "Username already exists")

    user = User(
        username=payload["username"],
        password_hash=hash_password(payload["password"]),
        role=payload.get("role", "viewer")
    )

    db.add(user)
    db.commit()

    return {"message": "User created"}


@router.post("/login")
def login(payload: dict, db=Depends(get_db)):

    user = db.query(User).filter(User.username == payload["username"]).first()

    if not user:
        raise HTTPException(401, "Invalid credentials")

    if not verify_password(payload["password"], user.password_hash):
        raise HTTPException(401, "Invalid credentials")

    token = create_access_token({
        "sub": user.username,
        "role": user.role
    })

    return {
        "access_token": token,
        "role": user.role
    }


def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(401, "Invalid token")