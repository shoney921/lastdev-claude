from abc import ABC, abstractmethod
from typing import List, Dict, Optional
import json
from openai import OpenAI
from anthropic import Anthropic
from ..core.config import settings


class AIProvider(ABC):
    @abstractmethod
    def chat(self, messages: List[Dict], system_prompt: str = "") -> str:
        pass

    @abstractmethod
    def analyze_post(self, content: str) -> Dict:
        pass


class OpenAIProvider(AIProvider):
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)

    def chat(self, messages: List[Dict], system_prompt: str = "") -> str:
        msgs = []
        if system_prompt:
            msgs.append({"role": "system", "content": system_prompt})
        msgs.extend(messages)

        response = self.client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=msgs,
            temperature=0.7,
            max_tokens=2000
        )
        return response.choices[0].message.content

    def analyze_post(self, content: str) -> Dict:
        system_prompt = """당신은 개발 위기 사례를 분석하는 전문가입니다.
주어진 글을 분석하여 다음 정보를 JSON 형식으로 추출해주세요:
- company_size: 회사 규모 (startup/small/medium/large/enterprise)
- company_stage: 회사 단계 (seed/series_a/series_b/growth/mature)
- industry: 산업 분야
- tech_stack: 사용된 기술 스택 (배열)
- architecture: 시스템 아키텍처 (monolith/microservices/serverless/hybrid)
- crisis_types: 위기 유형들 (배열, 예: 데이터_손실, 서비스_장애, 보안_침해, 기술_부채, 팀_갈등, 일정_지연 등)
- root_cause: 근본 원인
- decision_taken: 취해진 결정/해결책
- outcome: 결과 (success/partial_success/failure/ongoing)
- lesson_summary: 핵심 교훈 요약 (100자 이내)
- confidence_score: 분석 신뢰도 (0-100)

JSON만 반환하세요."""

        response = self.client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": content}
            ],
            temperature=0.3,
            max_tokens=1000,
            response_format={"type": "json_object"}
        )

        return json.loads(response.choices[0].message.content)


class AnthropicProvider(AIProvider):
    def __init__(self):
        self.client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)

    def chat(self, messages: List[Dict], system_prompt: str = "") -> str:
        response = self.client.messages.create(
            model="claude-3-sonnet-20240229",
            max_tokens=2000,
            system=system_prompt if system_prompt else "You are a helpful assistant.",
            messages=messages
        )
        return response.content[0].text

    def analyze_post(self, content: str) -> Dict:
        system_prompt = """당신은 개발 위기 사례를 분석하는 전문가입니다.
주어진 글을 분석하여 다음 정보를 JSON 형식으로 추출해주세요:
- company_size: 회사 규모 (startup/small/medium/large/enterprise)
- company_stage: 회사 단계 (seed/series_a/series_b/growth/mature)
- industry: 산업 분야
- tech_stack: 사용된 기술 스택 (배열)
- architecture: 시스템 아키텍처 (monolith/microservices/serverless/hybrid)
- crisis_types: 위기 유형들 (배열, 예: 데이터_손실, 서비스_장애, 보안_침해, 기술_부채, 팀_갈등, 일정_지연 등)
- root_cause: 근본 원인
- decision_taken: 취해진 결정/해결책
- outcome: 결과 (success/partial_success/failure/ongoing)
- lesson_summary: 핵심 교훈 요약 (100자 이내)
- confidence_score: 분석 신뢰도 (0-100)

JSON만 반환하세요."""

        response = self.client.messages.create(
            model="claude-3-sonnet-20240229",
            max_tokens=1000,
            system=system_prompt,
            messages=[{"role": "user", "content": content}]
        )

        text = response.content[0].text
        start = text.find("{")
        end = text.rfind("}") + 1
        if start != -1 and end > start:
            return json.loads(text[start:end])
        return {}


def get_ai_provider() -> AIProvider:
    if settings.AI_PROVIDER == "anthropic" and settings.ANTHROPIC_API_KEY:
        return AnthropicProvider()
    return OpenAIProvider()
