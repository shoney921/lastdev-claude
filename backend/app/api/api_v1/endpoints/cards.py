from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session, joinedload

from ....core.database import get_db
from ....api.deps import get_current_user
from ....models.user import User
from ....models.post import Post
from ....models.card import CaseStudyCard
from ....schemas.card import CardResponse, CardData
from ....services.card_service import create_or_update_card, get_card_by_slug

router = APIRouter()


@router.get("/{slug}", response_model=CardResponse)
def get_card(slug: str, db: Session = Depends(get_db)):
    try:
        card = get_card_by_slug(db, slug)
        return CardResponse(
            id=card.id,
            post_id=card.post_id,
            unique_slug=card.unique_slug,
            card_data=CardData(**card.card_data),
            og_image_url=card.og_image_url,
            created_at=card.created_at
        )
    except ValueError:
        raise HTTPException(status_code=404, detail="Card not found")


@router.post("/{post_id}/generate", response_model=CardResponse)
def generate_card(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    try:
        card = create_or_update_card(db, post_id)
        return CardResponse(
            id=card.id,
            post_id=card.post_id,
            unique_slug=card.unique_slug,
            card_data=CardData(**card.card_data),
            og_image_url=card.og_image_url,
            created_at=card.created_at
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{post_id}/regenerate", response_model=CardResponse)
def regenerate_card(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    try:
        card = create_or_update_card(db, post_id)
        return CardResponse(
            id=card.id,
            post_id=card.post_id,
            unique_slug=card.unique_slug,
            card_data=CardData(**card.card_data),
            og_image_url=card.og_image_url,
            created_at=card.created_at
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{slug}/og-data")
def get_og_data(slug: str, db: Session = Depends(get_db)):
    try:
        card = get_card_by_slug(db, slug)
        post = db.query(Post).filter(Post.id == card.post_id).first()

        return {
            "title": post.title if post else "Case Study",
            "description": card.card_data.get("lesson", "개발 위기 사례 연구"),
            "tech_stack": card.card_data.get("tech_stack", []),
            "crisis_types": card.card_data.get("crisis_types", []),
            "url": f"/cards/{slug}"
        }
    except ValueError:
        raise HTTPException(status_code=404, detail="Card not found")
