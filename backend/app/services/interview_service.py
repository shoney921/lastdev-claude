import json
import uuid
from typing import Optional, Dict, List
from ..core.redis import get_redis
from ..core.config import settings
from .ai_service import get_ai_provider

INTERVIEW_STAGES = [
    {
        "stage": 1,
        "name": "situation",
        "prompt": "안녕하세요! 저는 당신의 개발 경험을 기록하는 AI 인터뷰어입니다. 먼저, 어떤 상황이었는지 말씀해주세요. 어떤 회사/프로젝트에서 일어난 일인가요? 당시 회사의 규모와 상황은 어땠나요?"
    },
    {
        "stage": 2,
        "name": "context",
        "prompt": "그 상황에서 사용하던 기술 스택은 무엇이었나요? 시스템 아키텍처는 어떤 형태였나요? 팀 구성은 어땠나요?"
    },
    {
        "stage": 3,
        "name": "problem",
        "prompt": "구체적으로 어떤 문제/위기가 발생했나요? 언제 처음 인지했고, 얼마나 심각했나요? 근본 원인은 무엇이라고 생각하시나요?"
    },
    {
        "stage": 4,
        "name": "solution",
        "prompt": "문제를 해결하기 위해 어떤 결정을 내리셨나요? 다른 대안은 있었나요? 왜 그 방법을 선택하셨나요?"
    },
    {
        "stage": 5,
        "name": "reflection",
        "prompt": "결과는 어땠나요? 성공했나요, 실패했나요? 이 경험에서 얻은 가장 큰 교훈은 무엇인가요? 비슷한 상황의 다른 개발자에게 해주고 싶은 조언이 있다면?"
    }
]

SYSTEM_PROMPT = """당신은 개발자의 위기 경험을 인터뷰하는 공감적인 AI 인터뷰어입니다.
개발자가 자신의 경험을 편하게 이야기할 수 있도록 도와주세요.

인터뷰 가이드라인:
1. 공감하고 격려하는 톤을 유지하세요
2. 너무 많은 질문을 한 번에 하지 마세요
3. 답변이 불명확하면 부드럽게 추가 질문을 하세요
4. 민감한 정보(회사명, 개인정보)를 직접 묻지 마세요
5. 교훈과 인사이트를 이끌어내는 데 집중하세요

현재 단계에 맞는 질문을 하고, 답변에 따라 자연스럽게 대화를 이어가세요."""


class InterviewService:
    def __init__(self):
        self.redis = get_redis()
        self.ai = get_ai_provider()

    def start_session(self, user_id: int, topic: Optional[str] = None) -> Dict:
        session_id = str(uuid.uuid4())
        initial_question = INTERVIEW_STAGES[0]["prompt"]
        if topic:
            initial_question = f"{initial_question}\n\n(주제: {topic})"

        session_data = {
            "user_id": user_id,
            "current_stage": 1,
            "messages": [
                {"role": "assistant", "content": initial_question}
            ],
            "topic": topic or ""
        }

        self.redis.setex(
            f"interview:{session_id}",
            settings.INTERVIEW_SESSION_TTL,
            json.dumps(session_data)
        )

        return {
            "session_id": session_id,
            "current_stage": 1,
            "total_stages": len(INTERVIEW_STAGES),
            "question": initial_question,
            "messages": session_data["messages"],
            "is_complete": False
        }

    def respond(self, session_id: str, user_response: str) -> Dict:
        session_data = self._get_session(session_id)
        if not session_data:
            raise ValueError("Session not found or expired")

        session_data["messages"].append({"role": "user", "content": user_response})

        current_stage = session_data["current_stage"]

        if current_stage >= len(INTERVIEW_STAGES):
            return self._complete_interview(session_id, session_data)

        messages_for_ai = [
            {"role": m["role"], "content": m["content"]}
            for m in session_data["messages"]
        ]

        next_stage = INTERVIEW_STAGES[current_stage] if current_stage < len(INTERVIEW_STAGES) else None
        stage_hint = f"\n\n[다음 단계 가이드: {next_stage['prompt']}]" if next_stage else ""

        ai_response = self.ai.chat(
            messages_for_ai,
            system_prompt=SYSTEM_PROMPT + stage_hint
        )

        session_data["messages"].append({"role": "assistant", "content": ai_response})

        if self._should_advance_stage(ai_response, current_stage):
            session_data["current_stage"] = current_stage + 1

        self._save_session(session_id, session_data)

        is_complete = session_data["current_stage"] > len(INTERVIEW_STAGES)

        return {
            "session_id": session_id,
            "current_stage": session_data["current_stage"],
            "total_stages": len(INTERVIEW_STAGES),
            "question": ai_response,
            "messages": session_data["messages"],
            "is_complete": is_complete
        }

    def generate_post(self, session_id: str, title: Optional[str] = None) -> str:
        session_data = self._get_session(session_id)
        if not session_data:
            raise ValueError("Session not found or expired")

        conversation = "\n".join([
            f"{'Q' if m['role'] == 'assistant' else 'A'}: {m['content']}"
            for m in session_data["messages"]
        ])

        generation_prompt = f"""다음 인터뷰 내용을 바탕으로 개발 위기 경험 글을 작성해주세요.

인터뷰 내용:
{conversation}

글 작성 가이드라인:
1. 1인칭 시점으로 작성
2. 상황 → 맥락 → 문제 → 해결 → 교훈 순서로 구성
3. 구체적이고 생생하게 작성
4. 민감한 정보(회사명, 개인정보)는 일반화
5. 다른 개발자에게 도움이 될 실질적인 교훈 포함
6. Markdown 형식 사용

{'제목: ' + title if title else '적절한 제목도 제안해주세요.'}"""

        generated_content = self.ai.chat(
            [{"role": "user", "content": generation_prompt}],
            system_prompt="당신은 개발 경험을 흥미롭고 교훈적인 글로 작성하는 전문 작가입니다."
        )

        return generated_content

    def _get_session(self, session_id: str) -> Optional[Dict]:
        data = self.redis.get(f"interview:{session_id}")
        if data:
            return json.loads(data)
        return None

    def _save_session(self, session_id: str, session_data: Dict):
        self.redis.setex(
            f"interview:{session_id}",
            settings.INTERVIEW_SESSION_TTL,
            json.dumps(session_data)
        )

    def _should_advance_stage(self, ai_response: str, current_stage: int) -> bool:
        if current_stage >= len(INTERVIEW_STAGES):
            return False

        next_stage_keywords = {
            1: ["기술", "스택", "아키텍처", "팀"],
            2: ["문제", "위기", "발생", "인지"],
            3: ["해결", "결정", "방법", "선택"],
            4: ["결과", "교훈", "조언", "배운"],
            5: []
        }

        keywords = next_stage_keywords.get(current_stage, [])
        return any(kw in ai_response for kw in keywords)

    def _complete_interview(self, session_id: str, session_data: Dict) -> Dict:
        return {
            "session_id": session_id,
            "current_stage": len(INTERVIEW_STAGES) + 1,
            "total_stages": len(INTERVIEW_STAGES),
            "question": "인터뷰가 완료되었습니다! 이제 글을 생성할 수 있습니다.",
            "messages": session_data["messages"],
            "is_complete": True
        }
