from sqlalchemy.orm import Session
from ..models.post import Post, PostAIAnalysis, PostStatus
from .ai_service import get_ai_provider


def analyze_post_content(db: Session, post_id: int):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        return

    post.status = PostStatus.analyzing
    db.commit()

    try:
        ai = get_ai_provider()
        analysis_result = ai.analyze_post(f"제목: {post.title}\n\n{post.content}")

        existing_analysis = db.query(PostAIAnalysis).filter(
            PostAIAnalysis.post_id == post_id
        ).first()

        if existing_analysis:
            existing_analysis.company_size = analysis_result.get("company_size")
            existing_analysis.company_stage = analysis_result.get("company_stage")
            existing_analysis.industry = analysis_result.get("industry")
            existing_analysis.tech_stack = analysis_result.get("tech_stack", [])
            existing_analysis.architecture = analysis_result.get("architecture")
            existing_analysis.crisis_types = analysis_result.get("crisis_types", [])
            existing_analysis.root_cause = analysis_result.get("root_cause")
            existing_analysis.decision_taken = analysis_result.get("decision_taken")
            existing_analysis.outcome = analysis_result.get("outcome")
            existing_analysis.lesson_summary = analysis_result.get("lesson_summary")
            existing_analysis.confidence_score = analysis_result.get("confidence_score")
        else:
            analysis = PostAIAnalysis(
                post_id=post_id,
                company_size=analysis_result.get("company_size"),
                company_stage=analysis_result.get("company_stage"),
                industry=analysis_result.get("industry"),
                tech_stack=analysis_result.get("tech_stack", []),
                architecture=analysis_result.get("architecture"),
                crisis_types=analysis_result.get("crisis_types", []),
                root_cause=analysis_result.get("root_cause"),
                decision_taken=analysis_result.get("decision_taken"),
                outcome=analysis_result.get("outcome"),
                lesson_summary=analysis_result.get("lesson_summary"),
                confidence_score=analysis_result.get("confidence_score")
            )
            db.add(analysis)

        post.status = PostStatus.published
        db.commit()

    except Exception as e:
        print(f"Analysis failed for post {post_id}: {e}")
        post.status = PostStatus.published
        db.commit()
