from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session

from ....core.database import get_db
from ....api.deps import get_current_user
from ....models.user import User
from ....models.post import Post, WritingMode, PostStatus, AnonymityLevel
from ....schemas.interview import (
    InterviewStart, InterviewResponse, InterviewGenerateRequest
)
from ....services.interview_service import InterviewService
from ....services.analysis_service import analyze_post_content
from ....services.points_service import award_post_points

router = APIRouter()


@router.post("/start", response_model=InterviewResponse)
def start_interview(
    request: InterviewStart,
    current_user: User = Depends(get_current_user)
):
    service = InterviewService()
    result = service.start_session(current_user.id, request.topic)
    return InterviewResponse(**result)


@router.post("/respond", response_model=InterviewResponse)
def respond_to_interview(
    session_id: str,
    response: str,
    current_user: User = Depends(get_current_user)
):
    service = InterviewService()
    try:
        result = service.respond(session_id, response)
        return InterviewResponse(**result)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.post("/generate")
def generate_post_from_interview(
    request: InterviewGenerateRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    service = InterviewService()
    try:
        content = service.generate_post(request.session_id, request.title)

        title = request.title or "AI 인터뷰로 작성된 위기 경험"

        post = Post(
            user_id=current_user.id,
            title=title,
            content=content,
            writing_mode=WritingMode.ai_interview,
            anonymity_level=AnonymityLevel(request.anonymity_level),
            status=PostStatus.published
        )
        db.add(post)
        db.commit()
        db.refresh(post)

        # 백그라운드에서 AI 분석 및 포인트 부여
        background_tasks.add_task(analyze_post_content, db, post.id)
        background_tasks.add_task(award_post_points, db, current_user.id)

        return {
            "post_id": post.id,
            "title": post.title,
            "content": post.content,
            "status": post.status.value
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
