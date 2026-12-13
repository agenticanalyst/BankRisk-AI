from datetime import datetime, timedelta, timezone

import jwt


from ..permissions import require_roles
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session
from pwdlib import PasswordHash

from ..database import get_db
from ..models import User, RefreshToken
import hashlib
import secrets

from ..security import (
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

from ..auth_dependencies import get_current_user


# ==========================================
# ROUTER CONFIGURATION
# ==========================================

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# ==========================================
# PASSWORD HASHING
# ==========================================

password_hash = PasswordHash.recommended()


# ==========================================
# REGISTRATION SCHEMA
# ==========================================

class RegisterRequest(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    email: EmailStr

    password: str = Field(min_length=8, max_length=128)


class RegisterResponse(BaseModel):

    id: int

    name: str

    email: EmailStr

    role: str

    is_active: bool


# ==========================================
# LOGIN SCHEMA
# ==========================================

class LoginRequest(BaseModel):

    email: EmailStr

    password: str = Field(min_length=1, max_length=128)


class TokenResponse(BaseModel):

    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int

# ==========================================
# JWT TOKEN GENERATION
# ==========================================

def create_access_token(user: User) -> str:

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": str(user.id),
        "role": user.role,
        "exp": expire
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token

def create_refresh_token(user: User, db: Session):

    raw_token = secrets.token_urlsafe(48)

    token_hash = hashlib.sha256(
        raw_token.encode()
    ).hexdigest()

    expires_at = datetime.now(timezone.utc) + timedelta(days=7)

    db_token = RefreshToken(
        user_id=user.id,
        token_hash=token_hash,
        expires_at=expires_at
    )

    db.add(db_token)
    db.commit()

    return raw_token


# ==========================================
# USER REGISTRATION API
# ==========================================

@router.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    user_data: RegisterRequest,
    db: Session = Depends(get_db)
):

    email = str(user_data.email).lower()

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    hashed_password = password_hash.hash(
        user_data.password
    )

    new_user = User(
        name=user_data.name,
        email=email,
        hashed_password=hashed_password,
        role="user",
        is_active=True
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# ==========================================
# USER LOGIN API
# ==========================================

@router.post(
    "/login",
    response_model=TokenResponse
)
def login_user(
    user_data: LoginRequest,
    db: Session = Depends(get_db)
):

    email = str(user_data.email).lower()

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user or not password_hash.verify(
        user_data.password,
        user.hashed_password
    ):

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not user.is_active:

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive"
        )

    access_token = create_access_token(user)

    refresh_token = create_refresh_token(user, db)

    return {
       "access_token": access_token,
       "refresh_token": refresh_token,
       "token_type": "bearer",
       "expires_in": ACCESS_TOKEN_EXPIRE_MINUTES * 60
}


# ==========================================
# PROTECTED USER PROFILE API
# ==========================================

@router.get("/me")
def get_my_profile(
    current_user: User = Depends(get_current_user)
):

    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role
    }

@router.get("/admin-test")
def admin_test(
    current_user: User = Depends(require_roles("admin"))
):
    return {
        "message": "Admin access granted",
        "role": current_user.role
    }


@router.get("/analyst-test")
def analyst_test(
    current_user: User = Depends(require_roles("analyst", "admin"))
):
    return {
        "message": "Analyst access granted",
        "role": current_user.role
    }