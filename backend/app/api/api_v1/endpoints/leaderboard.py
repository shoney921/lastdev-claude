from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from datetime import datetime, timedelta
from typing import Optional, List

from ....core.database import get_db
from ....models.user import User, UserBadge, BadgeType
from ....models.post import Post, PostStatus, PostAIAnalysis

router = APIRouter()


@router.get("/")
def get_leaderboard(
    period: str = Query("all", regex="^(weekly|monthly|all)$"),
    category: str = Query("karma", regex="^(karma|posts|helpful)$"),
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    now = datetime.utcnow()
    if period == "weekly":
        start_date = now - timedelta(days=7)
    elif period == "monthly":
        start_date = now - timedelta(days=30)
    else:
        start_date = None

    if category == "karma":
        query = db.query(
            User.id,
            User.username,
            User.level,
            User.karma_points
        ).filter(User.is_active == True)

        if start_date:
            query = query.filter(User.created_at >= start_date)

        results = query.order_by(desc(User.karma_points)).limit(limit).all()

        return {
            "period": period,
            "category": category,
            "leaders": [
                {
                    "rank": idx + 1,
                    "user_id": r[0],
                    "username": r[1],
                    "level": r[2].value,
                    "score": r[3]
                }
                for idx, r in enumerate(results)
            ]
        }

    elif category == "posts":
        subquery = db.query(
            Post.user_id,
            func.count(Post.id).label("post_count")
        ).filter(Post.status == PostStatus.published)

        if start_date:
            subquery = subquery.filter(Post.created_at >= start_date)

        subquery = subquery.group_by(Post.user_id).subquery()

        results = db.query(
            User.id,
            User.username,
            User.level,
            subquery.c.post_count
        ).join(subquery, User.id == subquery.c.user_id).order_by(
            desc(subquery.c.post_count)
        ).limit(limit).all()

        return {
            "period": period,
            "category": category,
            "leaders": [
                {
                    "rank": idx + 1,
                    "user_id": r[0],
                    "username": r[1],
                    "level": r[2].value,
                    "score": r[3]
                }
                for idx, r in enumerate(results)
            ]
        }

    else:
        subquery = db.query(
            Post.user_id,
            func.sum(Post.helpful_count).label("total_helpful")
        ).filter(Post.status == PostStatus.published)

        if start_date:
            subquery = subquery.filter(Post.created_at >= start_date)

        subquery = subquery.group_by(Post.user_id).subquery()

        results = db.query(
            User.id,
            User.username,
            User.level,
            subquery.c.total_helpful
        ).join(subquery, User.id == subquery.c.user_id).order_by(
            desc(subquery.c.total_helpful)
        ).limit(limit).all()

        return {
            "period": period,
            "category": category,
            "leaders": [
                {
                    "rank": idx + 1,
                    "user_id": r[0],
                    "username": r[1],
                    "level": r[2].value,
                    "score": r[3] or 0
                }
                for idx, r in enumerate(results)
            ]
        }


@router.get("/tech-experts")
def get_tech_experts(
    tech_stack: Optional[str] = None,
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    query = db.query(
        User.id,
        User.username,
        User.level,
        func.count(Post.id).label("post_count"),
        func.sum(Post.helpful_count).label("total_helpful")
    ).join(Post, User.id == Post.user_id).join(
        PostAIAnalysis, Post.id == PostAIAnalysis.post_id
    ).filter(Post.status == PostStatus.published)

    if tech_stack:
        query = query.filter(PostAIAnalysis.tech_stack.contains([tech_stack]))

    results = query.group_by(User.id).order_by(
        desc(func.sum(Post.helpful_count))
    ).limit(limit).all()

    return {
        "tech_stack": tech_stack,
        "experts": [
            {
                "rank": idx + 1,
                "user_id": r[0],
                "username": r[1],
                "level": r[2].value,
                "post_count": r[3],
                "helpful_received": r[4] or 0
            }
            for idx, r in enumerate(results)
        ]
    }


@router.get("/best-cases")
def get_best_cases(
    crisis_type: Optional[str] = None,
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    query = db.query(
        Post.id,
        Post.title,
        Post.helpful_count,
        Post.view_count,
        User.username,
        User.level,
        PostAIAnalysis.crisis_types,
        PostAIAnalysis.lesson_summary
    ).join(User, Post.user_id == User.id).join(
        PostAIAnalysis, Post.id == PostAIAnalysis.post_id
    ).filter(Post.status == PostStatus.published)

    if crisis_type:
        query = query.filter(PostAIAnalysis.crisis_types.contains([crisis_type]))

    results = query.order_by(desc(Post.helpful_count)).limit(limit).all()

    return {
        "crisis_type": crisis_type,
        "cases": [
            {
                "rank": idx + 1,
                "post_id": r[0],
                "title": r[1],
                "helpful_count": r[2],
                "view_count": r[3],
                "author": r[4],
                "author_level": r[5].value,
                "crisis_types": r[6] or [],
                "lesson": r[7]
            }
            for idx, r in enumerate(results)
        ]
    }
