from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks, Query
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_
from typing import Optional, List

from ....core.database import get_db
from ....api.deps import get_current_user, get_current_user_optional
from ....models.user import User
from ....models.post import Post, PostAIAnalysis, PostStatus, WritingMode, AnonymityLevel, Tag, PostTag, PostReaction, ReactionType
from ....schemas.post import PostCreate, PostUpdate, PostResponse, PostListResponse, PostAIAnalysisResponse, AuthorResponse
from ....services.analysis_service import analyze_post_content
from ....services.points_service import award_post_points, award_helpful_points

router = APIRouter()


def post_to_response(post: Post, current_user_id: Optional[int] = None) -> PostResponse:
    author = None
    if post.anonymity_level == AnonymityLevel.level_1:
        author = AuthorResponse(
            id=post.author.id,
            username=post.author.username,
            level=post.author.level.value
        )
    elif post.anonymity_level == AnonymityLevel.level_2:
        author = AuthorResponse(
            id=post.author.id,
            username="익명의 개발자",
            level=post.author.level.value
        )

    ai_analysis = None
    if post.ai_analysis:
        ai_analysis = PostAIAnalysisResponse(
            company_size=post.ai_analysis.company_size,
            company_stage=post.ai_analysis.company_stage,
            industry=post.ai_analysis.industry,
            tech_stack=post.ai_analysis.tech_stack or [],
            architecture=post.ai_analysis.architecture,
            crisis_types=post.ai_analysis.crisis_types or [],
            root_cause=post.ai_analysis.root_cause,
            decision_taken=post.ai_analysis.decision_taken,
            outcome=post.ai_analysis.outcome,
            lesson_summary=post.ai_analysis.lesson_summary,
            confidence_score=post.ai_analysis.confidence_score
        )

    tags = [pt.tag.name for pt in post.tags] if post.tags else []

    return PostResponse(
        id=post.id,
        title=post.title,
        content=post.content,
        writing_mode=post.writing_mode.value,
        anonymity_level=post.anonymity_level.value,
        status=post.status.value,
        view_count=post.view_count,
        helpful_count=post.helpful_count,
        created_at=post.created_at,
        author=author,
        ai_analysis=ai_analysis,
        tags=tags,
        has_card=post.card is not None
    )


@router.post("/", response_model=PostResponse)
def create_post(
    post_in: PostCreate,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = Post(
        user_id=current_user.id,
        title=post_in.title,
        content=post_in.content,
        writing_mode=WritingMode(post_in.writing_mode),
        anonymity_level=AnonymityLevel(post_in.anonymity_level),
        status=PostStatus.draft
    )
    db.add(post)
    db.commit()
    db.refresh(post)

    for tag_name in post_in.tags:
        tag = db.query(Tag).filter(Tag.name == tag_name).first()
        if not tag:
            tag = Tag(name=tag_name)
            db.add(tag)
            db.commit()
            db.refresh(tag)
        post_tag = PostTag(post_id=post.id, tag_id=tag.id)
        db.add(post_tag)
    db.commit()

    db.refresh(post)
    return post_to_response(post, current_user.id)


@router.post("/{post_id}/publish", response_model=PostResponse)
def publish_post(
    post_id: int,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).options(
        joinedload(Post.author),
        joinedload(Post.ai_analysis),
        joinedload(Post.tags).joinedload(PostTag.tag),
        joinedload(Post.card)
    ).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    post.status = PostStatus.published
    db.commit()

    background_tasks.add_task(analyze_post_content, db, post_id)
    background_tasks.add_task(award_post_points, db, current_user.id)

    db.refresh(post)
    return post_to_response(post, current_user.id)


@router.get("/", response_model=PostListResponse)
def list_posts(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    tech_stack: Optional[str] = None,
    crisis_type: Optional[str] = None,
    company_size: Optional[str] = None,
    industry: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user_optional)
):
    query = db.query(Post).options(
        joinedload(Post.author),
        joinedload(Post.ai_analysis),
        joinedload(Post.tags).joinedload(PostTag.tag),
        joinedload(Post.card)
    ).filter(Post.status == PostStatus.published)

    if tech_stack:
        query = query.join(PostAIAnalysis).filter(
            PostAIAnalysis.tech_stack.contains([tech_stack])
        )

    if crisis_type:
        if not tech_stack:
            query = query.join(PostAIAnalysis)
        query = query.filter(
            PostAIAnalysis.crisis_types.contains([crisis_type])
        )

    if company_size:
        if not tech_stack and not crisis_type:
            query = query.join(PostAIAnalysis)
        query = query.filter(PostAIAnalysis.company_size == company_size)

    if industry:
        if not tech_stack and not crisis_type and not company_size:
            query = query.join(PostAIAnalysis)
        query = query.filter(PostAIAnalysis.industry == industry)

    if search:
        query = query.filter(
            or_(
                Post.title.ilike(f"%{search}%"),
                Post.content.ilike(f"%{search}%")
            )
        )

    total = query.count()
    posts = query.order_by(Post.created_at.desc()).offset(
        (page - 1) * page_size
    ).limit(page_size).all()

    current_user_id = current_user.id if current_user else None

    return PostListResponse(
        posts=[post_to_response(p, current_user_id) for p in posts],
        total=total,
        page=page,
        page_size=page_size
    )


@router.get("/{post_id}", response_model=PostResponse)
def get_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user_optional)
):
    post = db.query(Post).options(
        joinedload(Post.author),
        joinedload(Post.ai_analysis),
        joinedload(Post.tags).joinedload(PostTag.tag),
        joinedload(Post.card)
    ).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    post.view_count += 1
    db.commit()

    current_user_id = current_user.id if current_user else None
    return post_to_response(post, current_user_id)


@router.put("/{post_id}", response_model=PostResponse)
def update_post(
    post_id: int,
    post_in: PostUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).options(
        joinedload(Post.author),
        joinedload(Post.ai_analysis),
        joinedload(Post.tags).joinedload(PostTag.tag),
        joinedload(Post.card)
    ).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    if post_in.title is not None:
        post.title = post_in.title
    if post_in.content is not None:
        post.content = post_in.content
    if post_in.anonymity_level is not None:
        post.anonymity_level = AnonymityLevel(post_in.anonymity_level)
    if post_in.status is not None:
        post.status = PostStatus(post_in.status)

    db.commit()
    db.refresh(post)
    return post_to_response(post, current_user.id)


@router.delete("/{post_id}")
def delete_post(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    db.delete(post)
    db.commit()
    return {"message": "Post deleted"}


@router.post("/{post_id}/helpful")
def mark_helpful(
    post_id: int,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    existing = db.query(PostReaction).filter(
        PostReaction.post_id == post_id,
        PostReaction.user_id == current_user.id,
        PostReaction.type == ReactionType.helpful
    ).first()

    if existing:
        db.delete(existing)
        post.helpful_count = max(0, post.helpful_count - 1)
        db.commit()
        return {"message": "Helpful removed", "helpful_count": post.helpful_count}

    reaction = PostReaction(
        post_id=post_id,
        user_id=current_user.id,
        type=ReactionType.helpful
    )
    db.add(reaction)
    post.helpful_count += 1
    db.commit()

    background_tasks.add_task(award_helpful_points, db, post.user_id, current_user.id)

    return {"message": "Marked as helpful", "helpful_count": post.helpful_count}
