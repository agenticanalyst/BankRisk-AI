from datetime import datetime, timedelta, timezone
import hashlib
import secrets

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User, RefreshToken
from ..security import ACCESS_TOKEN_EXPIRE_MINUTES
from .auth import create_access_token


router = APIRouter(prefix="/auth", tags=["Authentication"])


class RefreshRequest(BaseModel):
    refresh_token: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int


class MessageResponse(BaseModel):
    message: str


def hash_token(token: str):
    return hashlib.sha256(token.encode()).hexdigest()


@router.post("/refresh", response_model=TokenResponse)
def refresh_access_token(
    data: RefreshRequest,
    db: Session = Depends(get_db)
):
    token_hash = hash_token(data.refresh_token)

    stored_token = db.query(RefreshToken).filter(
        RefreshToken.token_hash == token_hash,
        RefreshToken.revoked_at.is_(None)
    ).first()

    if not stored_token:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    expires_at = stored_token.expires_at

    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)

    if expires_at <= datetime.now(timezone.utc):
        raise HTTPException(status_code=401, detail="Refresh token expired")

    user = db.query(User).filter(
        User.id == stored_token.user_id
    ).first()

    if not user or not user.is_active:
        raise HTTPException(status_code=401, detail="User is unavailable")

    # Revoke old refresh token
    stored_token.revoked_at = datetime.now(timezone.utc)

    # Generate new tokens
    new_access_token = create_access_token(user)
    new_refresh_token = secrets.token_urlsafe(48)

    new_record = RefreshToken(
        user_id=user.id,
        token_hash=hash_token(new_refresh_token),
        expires_at=datetime.now(timezone.utc) + timedelta(days=7)
    )

    db.add(new_record)
    db.commit()

    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer",
        "expires_in": ACCESS_TOKEN_EXPIRE_MINUTES * 60
    }


@router.post("/logout", response_model=MessageResponse)
def logout(
    data: RefreshRequest,
    db: Session = Depends(get_db)
):
    token_hash = hash_token(data.refresh_token)

    stored_token = db.query(RefreshToken).filter(
        RefreshToken.token_hash == token_hash,
        RefreshToken.revoked_at.is_(None)
    ).first()

    if stored_token:
        stored_token.revoked_at = datetime.now(timezone.utc)
        db.commit()

    return {"message": "Logged out successfully"}