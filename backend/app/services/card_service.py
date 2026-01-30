import uuid
import json
from sqlalchemy.orm import Session
from ..models.post import Post
from ..models.card import CaseStudyCard
from .ai_service import get_ai_provider


def generate_card_content(db: Session, post_id: int) -> dict:
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise ValueError("Post not found")

    ai = get_ai_provider()

    prompt = f"""다음 글을 바탕으로 Case Study 카드 콘텐츠를 생성해주세요.
STAR 형식으로 구조화해주세요:

글 제목: {post.title}

글 내용:
{post.content}

다음 JSON 형식으로 반환해주세요:
{{
    "context": "상황 설명 (2-3문장)",
    "challenge": "발생한 위기/문제 (2-3문장)",
    "action": "취한 조치/해결책 (2-3문장)",
    "result": "결과 (1-2문장)",
    "lesson": "핵심 교훈 (1문장)",
    "tech_stack": ["기술1", "기술2"],
    "crisis_types": ["위기유형1", "위기유형2"]
}}

JSON만 반환하세요."""

    response = ai.chat(
        [{"role": "user", "content": prompt}],
        system_prompt="당신은 개발 위기 사례를 간결한 카드 형식으로 요약하는 전문가입니다. JSON 형식으로만 응답하세요."
    )

    try:
        start = response.find("{")
        end = response.rfind("}") + 1
        if start != -1 and end > start:
            return json.loads(response[start:end])
    except json.JSONDecodeError:
        pass

    return {
        "context": "상황 정보를 추출할 수 없습니다.",
        "challenge": "위기 정보를 추출할 수 없습니다.",
        "action": "조치 정보를 추출할 수 없습니다.",
        "result": "결과 정보를 추출할 수 없습니다.",
        "lesson": "교훈을 추출할 수 없습니다.",
        "tech_stack": [],
        "crisis_types": []
    }


def create_or_update_card(db: Session, post_id: int) -> CaseStudyCard:
    card_data = generate_card_content(db, post_id)

    existing_card = db.query(CaseStudyCard).filter(
        CaseStudyCard.post_id == post_id
    ).first()

    if existing_card:
        existing_card.card_data = card_data
        db.commit()
        db.refresh(existing_card)
        return existing_card

    unique_slug = str(uuid.uuid4())[:8]

    card = CaseStudyCard(
        post_id=post_id,
        unique_slug=unique_slug,
        card_data=card_data
    )
    db.add(card)
    db.commit()
    db.refresh(card)

    return card


def get_card_by_slug(db: Session, slug: str) -> CaseStudyCard:
    card = db.query(CaseStudyCard).filter(
        CaseStudyCard.unique_slug == slug
    ).first()
    if not card:
        raise ValueError("Card not found")
    return card
