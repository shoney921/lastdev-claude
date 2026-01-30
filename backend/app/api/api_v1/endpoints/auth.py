from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from datetime import timedelta
import secrets

from ....core.database import get_db
from ....core.security import get_password_hash, verify_password, create_access_token
from ....core.config import settings
from ....core.redis import get_redis
from ....models.user import User, UserVerification, UserBadge, VerificationType, BadgeType
from ....schemas.user import (
    UserCreate, UserLogin, UserResponse, Token,
    EmailVerificationRequest, EmailVerificationConfirm
)
from ....services.email_service import send_verification_email

router = APIRouter()


@router.post("/register", response_model=UserResponse)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    existing_email = db.query(User).filter(User.email == user_in.email).first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    existing_username = db.query(User).filter(User.username == user_in.username).first()
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )

    user = User(
        email=user_in.email,
        hashed_password=get_password_hash(user_in.password),
        username=user_in.username,
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    response = UserResponse(
        id=user.id,
        email=user.email,
        username=user.username,
        role=user.role.value,
        level=user.level.value,
        karma_points=user.karma_points,
        is_active=user.is_active,
        created_at=user.created_at,
        badges=[],
        is_verified=False
    )
    return response


@router.post("/login", response_model=Token)
def login(user_in: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_in.email).first()
    if not user or not verify_password(user_in.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User is inactive"
        )

    access_token = create_access_token(
        data={"sub": str(user.id)},
        expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    return Token(access_token=access_token)


@router.post("/verify-email/send")
def send_verification_code(
    request: EmailVerificationRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == request.email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    code = secrets.token_hex(3).upper()

    redis = get_redis()
    redis.setex(f"email_verification:{request.email}", 600, code)

    background_tasks.add_task(send_verification_email, request.email, code)

    return {"message": "Verification code sent"}


@router.post("/verify-email/confirm")
def confirm_email_verification(
    request: EmailVerificationConfirm,
    db: Session = Depends(get_db)
):
    redis = get_redis()
    stored_code = redis.get(f"email_verification:{request.email}")

    if not stored_code or stored_code != request.code:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired verification code"
        )

    user = db.query(User).filter(User.email == request.email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    email_domain = request.email.split("@")[1]
    is_company_email = email_domain not in ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "naver.com", "daum.net", "hanmail.net"]

    verification = UserVerification(
        user_id=user.id,
        type=VerificationType.COMPANY_EMAIL if is_company_email else VerificationType.EMAIL,
        extra_data={"domain": email_domain}
    )
    verification.verified_at = verification.created_at
    db.add(verification)

    if is_company_email:
        existing_badge = db.query(UserBadge).filter(
            UserBadge.user_id == user.id,
            UserBadge.badge_type == BadgeType.verified_developer
        ).first()
        if not existing_badge:
            badge = UserBadge(
                user_id=user.id,
                badge_type=BadgeType.verified_developer,
                extra_data={"domain": email_domain}
            )
            db.add(badge)

    db.commit()
    redis.delete(f"email_verification:{request.email}")

    return {
        "message": "Email verified successfully",
        "is_company_email": is_company_email,
        "badge_awarded": is_company_email
    }
