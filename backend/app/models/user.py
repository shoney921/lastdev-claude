from sqlalchemy import Column, Integer, String, DateTime, Enum, ForeignKey, JSON, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from ..core.database import Base


class UserRole(str, enum.Enum):
    user = "user"
    moderator = "moderator"
    admin = "admin"


class UserLevel(str, enum.Enum):
    newcomer = "newcomer"
    survivor = "survivor"
    veteran = "veteran"
    crisis_master = "crisis_master"
    legend = "legend"


class BadgeType(str, enum.Enum):
    verified_developer = "verified_developer"
    first_post = "first_post"
    helpful_10 = "helpful_10"
    helpful_50 = "helpful_50"
    helpful_100 = "helpful_100"
    crisis_survivor = "crisis_survivor"
    top_contributor = "top_contributor"


class VerificationType(str, enum.Enum):
    email = "email"
    company_email = "company_email"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    role = Column(Enum(UserRole), default=UserRole.user)
    level = Column(Enum(UserLevel), default=UserLevel.newcomer)
    karma_points = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    verifications = relationship("UserVerification", back_populates="user")
    badges = relationship("UserBadge", back_populates="user")
    posts = relationship("Post", back_populates="author")
    reactions = relationship("PostReaction", back_populates="user")


class UserVerification(Base):
    __tablename__ = "user_verifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    type = Column(Enum(VerificationType), nullable=False)
    verified_at = Column(DateTime(timezone=True))
    extra_data = Column(JSON, default={})
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="verifications")


class UserBadge(Base):
    __tablename__ = "user_badges"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    badge_type = Column(Enum(BadgeType), nullable=False)
    earned_at = Column(DateTime(timezone=True), server_default=func.now())
    extra_data = Column(JSON, default={})

    user = relationship("User", back_populates="badges")
