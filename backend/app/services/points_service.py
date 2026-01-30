from sqlalchemy.orm import Session
from ..models.user import User, UserBadge, UserLevel, BadgeType
from ..models.post import Post, PostStatus


POINTS = {
    "post_created": 50,
    "helpful_received": 10,
    "helpful_given": 2,
}

LEVEL_REQUIREMENTS = {
    UserLevel.newcomer: {"posts": 0, "helpful_received": 0},
    UserLevel.survivor: {"posts": 1, "helpful_received": 0},
    UserLevel.veteran: {"posts": 3, "helpful_received": 10},
    UserLevel.crisis_master: {"posts": 5, "helpful_received": 50},
    UserLevel.legend: {"posts": 10, "helpful_received": 100},
}


def award_post_points(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return

    user.karma_points += POINTS["post_created"]

    post_count = db.query(Post).filter(
        Post.user_id == user_id,
        Post.status == PostStatus.published
    ).count()

    if post_count == 1:
        existing = db.query(UserBadge).filter(
            UserBadge.user_id == user_id,
            UserBadge.badge_type == BadgeType.first_post
        ).first()
        if not existing:
            badge = UserBadge(user_id=user_id, badge_type=BadgeType.first_post)
            db.add(badge)

    update_user_level(db, user)
    db.commit()


def award_helpful_points(db: Session, post_author_id: int, reactor_id: int):
    author = db.query(User).filter(User.id == post_author_id).first()
    if author:
        author.karma_points += POINTS["helpful_received"]
        update_user_level(db, author)
        check_helpful_badges(db, author)

    reactor = db.query(User).filter(User.id == reactor_id).first()
    if reactor:
        reactor.karma_points += POINTS["helpful_given"]

    db.commit()


def update_user_level(db: Session, user: User):
    post_count = db.query(Post).filter(
        Post.user_id == user.id,
        Post.status == PostStatus.published
    ).count()

    total_helpful = db.query(Post).filter(
        Post.user_id == user.id,
        Post.status == PostStatus.published
    ).with_entities(Post.helpful_count).all()
    helpful_received = sum(p[0] for p in total_helpful)

    new_level = UserLevel.newcomer
    for level in [UserLevel.legend, UserLevel.crisis_master, UserLevel.veteran, UserLevel.survivor]:
        req = LEVEL_REQUIREMENTS[level]
        if post_count >= req["posts"] and helpful_received >= req["helpful_received"]:
            new_level = level
            break

    if new_level != user.level:
        user.level = new_level


def check_helpful_badges(db: Session, user: User):
    total_helpful = db.query(Post).filter(
        Post.user_id == user.id,
        Post.status == PostStatus.published
    ).with_entities(Post.helpful_count).all()
    helpful_received = sum(p[0] for p in total_helpful)

    badge_thresholds = [
        (10, BadgeType.helpful_10),
        (50, BadgeType.helpful_50),
        (100, BadgeType.helpful_100),
    ]

    for threshold, badge_type in badge_thresholds:
        if helpful_received >= threshold:
            existing = db.query(UserBadge).filter(
                UserBadge.user_id == user.id,
                UserBadge.badge_type == badge_type
            ).first()
            if not existing:
                badge = UserBadge(user_id=user.id, badge_type=badge_type)
                db.add(badge)
