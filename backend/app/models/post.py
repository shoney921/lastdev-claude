from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, ForeignKey, JSON, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from ..core.database import Base


class WritingMode(str, enum.Enum):
    ai_interview = "ai_interview"
    free_writing = "free_writing"
    one_line = "one_line"
    template = "template"


class AnonymityLevel(str, enum.Enum):
    level_1 = "level_1"  # Show author
    level_2 = "level_2"  # Anonymous with company hint
    level_3 = "level_3"  # Fully anonymous


class PostStatus(str, enum.Enum):
    draft = "draft"
    published = "published"
    analyzing = "analyzing"
    archived = "archived"


class ReactionType(str, enum.Enum):
    helpful = "helpful"


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(500), nullable=False)
    content = Column(Text, nullable=False)
    writing_mode = Column(Enum(WritingMode), default=WritingMode.free_writing)
    anonymity_level = Column(Enum(AnonymityLevel), default=AnonymityLevel.level_1)
    status = Column(Enum(PostStatus), default=PostStatus.draft)
    view_count = Column(Integer, default=0)
    helpful_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    author = relationship("User", back_populates="posts")
    ai_analysis = relationship("PostAIAnalysis", back_populates="post", uselist=False)
    reactions = relationship("PostReaction", back_populates="post")
    tags = relationship("PostTag", back_populates="post")
    card = relationship("CaseStudyCard", back_populates="post", uselist=False)


class PostAIAnalysis(Base):
    __tablename__ = "post_ai_analysis"

    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"), unique=True, nullable=False)
    company_size = Column(String(100))
    company_stage = Column(String(100))
    industry = Column(String(100))
    tech_stack = Column(JSON, default=[])
    architecture = Column(String(200))
    crisis_types = Column(JSON, default=[])
    root_cause = Column(Text)
    decision_taken = Column(Text)
    outcome = Column(String(100))
    lesson_summary = Column(Text)
    confidence_score = Column(Integer)
    analyzed_at = Column(DateTime(timezone=True), server_default=func.now())

    post = relationship("Post", back_populates="ai_analysis")


class PostReaction(Base):
    __tablename__ = "post_reactions"

    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    type = Column(Enum(ReactionType), default=ReactionType.helpful)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    post = relationship("Post", back_populates="reactions")
    user = relationship("User", back_populates="reactions")


class Tag(Base):
    __tablename__ = "tags"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    category = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    posts = relationship("PostTag", back_populates="tag")


class PostTag(Base):
    __tablename__ = "post_tags"

    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"), nullable=False)
    tag_id = Column(Integer, ForeignKey("tags.id"), nullable=False)

    post = relationship("Post", back_populates="tags")
    tag = relationship("Tag", back_populates="posts")
