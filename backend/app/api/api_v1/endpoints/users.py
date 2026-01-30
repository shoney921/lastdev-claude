from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ....core.database import get_db
from ....api.deps import get_current_user
from ....models.user import User, UserBadge
from ....models.post import Post, PostStatus
from ....schemas.user import UserResponse, BadgeResponse

router = APIRouter()


@router.get("/me", response_model=UserResponse)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    badges = [BadgeResponse(badge_type=b.badge_type.value, earned_at=b.earned_at) for b in current_user.badges]
    is_verified = any(b.badge_type.value == "verified_developer" for b in current_user.badges)

    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        username=current_user.username,
        role=current_user.role.value,
        level=current_user.level.value,
        karma_points=current_user.karma_points,
        is_active=current_user.is_active,
        created_at=current_user.created_at,
        badges=badges,
        is_verified=is_verified
    )


@router.get("/{user_id}/profile")
def get_user_profile(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    badges = [BadgeResponse(badge_type=b.badge_type.value, earned_at=b.earned_at) for b in user.badges]
    is_verified = any(b.badge_type.value == "verified_developer" for b in user.badges)

    post_count = db.query(Post).filter(
        Post.user_id == user_id,
        Post.status == PostStatus.published
    ).count()

    total_helpful = db.query(Post).filter(
        Post.user_id == user_id,
        Post.status == PostStatus.published
    ).with_entities(Post.helpful_count).all()
    helpful_received = sum(p[0] for p in total_helpful)

    return {
        "id": user.id,
        "username": user.username,
        "level": user.level.value,
        "karma_points": user.karma_points,
        "badges": badges,
        "is_verified": is_verified,
        "post_count": post_count,
        "helpful_received": helpful_received,
        "created_at": user.created_at
    }
