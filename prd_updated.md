# 멸종위기 개발 PRD (v2)

## 1. 제품 개요

### 1.1 제품 한 줄 정의
실패 직전의 개발 경험을 수집하고, AI가 이를 구조화하여 CTO와 리드 개발자의 의사결정을 돕는 지식 플랫폼

### 1.2 핵심 문제
- 실패 경험은 공유되지 않거나 흩어져 있음
- 의사결정자는 비슷한 상황의 실제 사례를 찾기 어려움
- 커뮤니티 글은 시간이 지나도 자산으로 남지 않음
- **개발자의 위기 극복 경험이 경력 자산으로 인정받지 못함**

### 1.3 해결 방식
- 개발자가 실패/위기 경험을 자유롭게 작성
- AI가 자동으로 핵심 정보를 구조화하여 DB화
- 누적 데이터를 검색·분석 가능한 형태로 제공
- **작성된 경험을 "Crisis Case Study"로 자산화하여 기여자에게 가치 환원**

---

## 2. 타겟 사용자

### 2.1 1차 타겟 (핵심 수익 고객)
- 스타트업 CTO
- 테크 리드 / 팀 리드
- 기술 의사결정권자

### 2.2 2차 타겟 (콘텐츠 공급자)
- 실무 개발자
- 시니어 엔지니어
- 스타트업 초기 멤버

---

## 3. 콘텐츠 기여 인센티브 설계 ✨ (신규)

### 3.1 핵심 원칙
| 원칙 | 설명 |
|------|------|
| 리프레이밍 | "실패담 공유" → "문제 해결 역량 증명"으로 인식 전환 |
| 심리적 안전감 | 익명성 보장으로 솔직한 공유 유도 |
| 가치 환원 | 기여자에게 경력 자산 및 커뮤니티 명성 제공 |
| 낮은 진입장벽 | AI 보조로 작성 허들 최소화 |

### 3.2 경력 자산화 (Portfolio化)

#### Crisis Case Study 카드
작성된 경험을 전문적인 케이스 스터디 형태로 자동 변환

**카드 구성 요소:**
- 상황 요약 (Context)
- 직면한 위기 (Challenge)
- 선택한 해결책 (Action)
- 결과 및 임팩트 (Result)
- 핵심 교훈 (Lesson)

**활용 방식:**
- 고유 URL로 외부 공유 가능
- LinkedIn, 이력서, 포트폴리오에 첨부
- PDF/이미지 다운로드 지원
- "이 개발자는 N개의 위기를 극복한 경험이 있습니다" 뱃지 발급

### 3.3 익명성 + 검증 시스템

#### 익명성 레벨
| 레벨 | 노출 정보 | 용도 |
|------|----------|------|
| Level 1 (완전 익명) | 회사 규모/산업군만 노출 | 민감한 내용 공유 시 |
| Level 2 (부분 공개) | 회사 유형 + 역할 노출 | 일반적인 공유 |
| Level 3 (실명) | 작성자 프로필 공개 | 경력 자산화 극대화 |

#### 검증 시스템
- **회사 이메일 인증**: "Verified Developer" 뱃지 부여
- **GitHub 연동** (선택): 기술 스택 자동 검증
- **LinkedIn 연동** (선택): 경력 정보 신뢰도 강화

### 3.4 커뮤니티 명성 시스템

#### 기여자 등급
| 등급 | 조건 | 혜택 |
|------|------|------|
| 🌱 Newcomer | 가입 | 기본 기능 |
| 🛡️ Survivor | 사례 1개 작성 | 전체 사례 열람권 |
| ⚔️ Veteran | 사례 3개 + 도움됨 10회 | 프로필 하이라이트 |
| 🏆 Crisis Master | 사례 5개+ + 도움됨 50회 | 월간 뉴스레터 소개, 채용 연결 우선권 |
| 👑 Legend | 사례 10개+ + 커뮤니티 선정 | 멘토 자격, 수익 쉐어 대상 |

#### 활동 포인트 (Karma)
- 사례 작성: +50 포인트
- "도움됐어요" 받음: +10 포인트
- 댓글/피드백 작성: +5 포인트
- 다른 사례에 "도움됐어요": +2 포인트

#### 리더보드
- 주간/월간 Top 기여자 공개
- 기술 스택별 전문가 하이라이트
- 위기 유형별 베스트 사례 선정

### 3.5 콘텐츠 작성 허들 낮추기

#### AI 인터뷰 모드 (핵심 기능)
빈 에디터 대신 AI가 대화형으로 질문하여 글 자동 생성

**인터뷰 플로우:**
```
AI: "어떤 상황이었나요? 간단히 설명해주세요."
User: "서비스 런칭 직전에 DB가 날아갔어요"

AI: "그때 팀 규모와 기술 스택은 어땠나요?"
User: "5명, PostgreSQL 썼어요"

AI: "어떻게 해결하셨나요?"
User: "백업이 없어서 수동 복구했어요..."

AI: "지금 돌아본다면 어떻게 했을 것 같으세요?"
User: "자동 백업 무조건 설정했을 거예요"

→ AI가 자동으로 구조화된 글 생성
→ 사용자가 검토 후 수정/게시
```

#### 작성 옵션 다양화
| 모드 | 소요 시간 | 설명 |
|------|----------|------|
| 🎙️ AI 인터뷰 | 5분 | 대화형 질문 응답 |
| ✍️ 자유 작성 | 10분+ | Markdown 에디터 |
| ⚡ 한줄 교훈 | 1분 | 핵심 교훈만 작성 |
| 📋 템플릿 | 7분 | 구조화된 양식 채우기 |

#### 작성 보조 기능
- 실시간 AI 제안: "이 부분을 더 구체적으로 작성하면 도움이 될 것 같아요"
- 유사 사례 참고: "비슷한 상황의 다른 사례를 참고해보세요"
- 자동 태그 추천
- 임시 저장 자동화 (30초마다)

---

## 4. 핵심 사용자 시나리오

### 4.1 글 작성자 플로우 (개선)
```
1. 로그인 (이메일/GitHub/LinkedIn)
2. 회사 이메일 인증 → "Verified Developer" 뱃지 획득
3. "경험 공유하기" 클릭
4. 작성 모드 선택 (AI 인터뷰 / 자유작성 / 한줄교훈 / 템플릿)
5. [AI 인터뷰 선택 시] 대화형 질문 응답
6. AI 생성 초안 검토 및 수정
7. 익명성 레벨 선택 (Level 1/2/3)
8. 게시 → +50 포인트 획득 → 등급 업데이트
9. Crisis Case Study 카드 자동 생성
10. 외부 공유 링크 복사 (LinkedIn 등)
```

### 4.2 소비자(CTO) 플로우
```
1. 로그인
2. 조건 기반 검색 (회사 규모, 스택, 상황)
3. 사례 목록 확인 (작성자 등급, 검증 뱃지 표시)
4. AI 요약 리포트 확인
5. 유사 사례 비교
6. "도움됐어요" 투표 → 작성자에게 포인트 부여
```

---

## 5. 기능 요구사항 (MVP)

### 5.1 인증/권한
- 이메일 기반 로그인
- **GitHub OAuth 로그인**
- **LinkedIn OAuth 로그인**
- **회사 이메일 도메인 인증 (Verified 뱃지)**
- 역할: 일반 사용자 / 프리미엄 사용자 / 관리자

### 5.2 글 작성 기능
- **AI 인터뷰 모드** (대화형 글 생성)
- Markdown 에디터 (자유 작성)
- **한줄 교훈 모드**
- **템플릿 모드**
- **익명성 레벨 선택** (Level 1/2/3)
- 태그 (선택, AI 자동 추천)
- 임시 저장 (자동 30초)

### 5.3 AI 구조화 기능 (백엔드 트리거)
글 저장 시 비동기로 실행

**추출 필드:**
- 회사 규모 (숫자)
- 회사 단계 (초기/성장/성숙)
- 산업군
- 기술 스택 (배열)
- 아키텍처 유형
- 위기 유형 (다중 선택)
- 핵심 원인
- 실제 선택
- 결과 (개선/실패/보류)
- 교훈 요약

### 5.4 Crisis Case Study 카드 (신규)
- AI 기반 자동 생성
- 고유 URL 발급
- 외부 공유 기능 (LinkedIn, Twitter)
- PDF/이미지 다운로드
- OG 태그 최적화 (SNS 미리보기)

### 5.5 검색 및 필터
- 회사 규모 범위
- 기술 스택
- 위기 유형
- 결과
- **작성자 등급 필터**
- **Verified 작성자만 보기**

### 5.6 사례 상세 페이지
- 원문 글
- AI 요약 카드
- 구조화 데이터 섹션
- **작성자 프로필 (등급, 뱃지, 기여 통계)**
- 유사 사례 추천
- **"도움됐어요" 버튼**

### 5.7 프로필 및 명성 시스템 (신규)
- 기여자 등급 표시
- 누적 포인트 (Karma)
- 작성 사례 목록
- 획득 뱃지
- Crisis Case Study 카드 갤러리
- **공개 프로필 URL** (포트폴리오용)

### 5.8 리더보드 (신규)
- 주간/월간 Top 기여자
- 기술 스택별 전문가
- 위기 유형별 베스트 사례

---

## 6. 비기능 요구사항

- AI 분석은 사용자 UX를 막지 않음 (비동기)
- 모든 데이터는 수정 가능 (AI 결과 재학습용)
- 로그 및 추출 실패 추적
- **AI 인터뷰 응답 시간 < 3초**
- **Case Study 카드 생성 < 10초**
- **포인트/등급 업데이트 실시간 반영**

---

## 7. 기술 아키텍처

### 7.1 프론트엔드
- React (Vite)
- TypeScript
- 상태관리: TanStack Query
- UI: Tailwind CSS

### 7.2 백엔드
- FastAPI
- JWT 인증
- **OAuth 2.0 (GitHub, LinkedIn)**
- BackgroundTasks / Celery (AI 처리)

### 7.3 DB (PostgreSQL)

**주요 테이블:**
- users
- **user_verifications**
- **user_points**
- **user_badges**
- posts
- post_ai_analysis
- **post_reactions** (도움됐어요)
- **case_study_cards**
- tags
- post_tags

---

## 8. DB 스키마 (초안)

### users
| 필드 | 타입 | 설명 |
|------|------|------|
| id | PK | |
| email | VARCHAR | |
| role | ENUM | 일반/프리미엄/관리자 |
| level | ENUM | Newcomer/Survivor/Veteran/CrisisMaster/Legend |
| karma_points | INT | 누적 포인트 |
| github_id | VARCHAR | nullable |
| linkedin_id | VARCHAR | nullable |
| created_at | TIMESTAMP | |

### user_verifications
| 필드 | 타입 | 설명 |
|------|------|------|
| id | PK | |
| user_id | FK | |
| type | ENUM | email_domain/github/linkedin |
| verified_at | TIMESTAMP | |
| metadata | JSONB | 인증 상세 정보 |

### user_badges
| 필드 | 타입 | 설명 |
|------|------|------|
| id | PK | |
| user_id | FK | |
| badge_type | ENUM | verified_developer/survivor/veteran 등 |
| earned_at | TIMESTAMP | |

### posts
| 필드 | 타입 | 설명 |
|------|------|------|
| id | PK | |
| user_id | FK | |
| title | VARCHAR | |
| content | TEXT | |
| writing_mode | ENUM | ai_interview/free/one_liner/template |
| anonymity_level | ENUM | level_1/level_2/level_3 |
| status | ENUM | draft/published/archived |
| helpful_count | INT | 도움됐어요 수 |
| created_at | TIMESTAMP | |
| published_at | TIMESTAMP | nullable |

### post_ai_analysis
| 필드 | 타입 | 설명 |
|------|------|------|
| post_id | FK/PK | |
| company_size | INT | |
| company_stage | ENUM | |
| industry | VARCHAR | |
| tech_stack | JSONB | |
| architecture | VARCHAR | |
| crisis_types | JSONB | |
| root_cause | TEXT | |
| decision_taken | TEXT | |
| outcome | ENUM | improved/failed/pending |
| lesson_summary | TEXT | |

### post_reactions
| 필드 | 타입 | 설명 |
|------|------|------|
| id | PK | |
| post_id | FK | |
| user_id | FK | |
| type | ENUM | helpful |
| created_at | TIMESTAMP | |

### case_study_cards
| 필드 | 타입 | 설명 |
|------|------|------|
| id | PK | |
| post_id | FK | |
| unique_slug | VARCHAR | 공유 URL용 |
| card_data | JSONB | 카드 콘텐츠 |
| thumbnail_url | VARCHAR | OG 이미지 |
| view_count | INT | |
| created_at | TIMESTAMP | |

### tags
| 필드 | 타입 | 설명 |
|------|------|------|
| id | PK | |
| name | VARCHAR | |
| category | ENUM | tech_stack/crisis_type/industry |

### post_tags
| 필드 | 타입 | 설명 |
|------|------|------|
| post_id | FK | |
| tag_id | FK | |

---

## 9. API 엔드포인트

### 인증
```
POST /auth/register          # 회원가입
POST /auth/login             # 로그인
POST /auth/oauth/github      # GitHub OAuth
POST /auth/oauth/linkedin    # LinkedIn OAuth
POST /auth/verify-email      # 회사 이메일 인증
```

### 사용자
```
GET  /users/me               # 내 프로필
GET  /users/me/points        # 내 포인트 내역
GET  /users/me/badges        # 내 뱃지
GET  /users/{id}/profile     # 공개 프로필 (포트폴리오)
GET  /leaderboard            # 리더보드
```

### 게시글
```
POST /posts                  # 글 작성
GET  /posts                  # 글 목록 (필터)
GET  /posts/{id}             # 글 상세
PUT  /posts/{id}             # 글 수정
DELETE /posts/{id}           # 글 삭제
PUT  /posts/{id}/ai-analysis # AI 분석 결과 수정
POST /posts/{id}/helpful     # 도움됐어요
DELETE /posts/{id}/helpful   # 도움됐어요 취소
```

### AI 인터뷰
```
POST /interview/start        # 인터뷰 세션 시작
POST /interview/respond      # 답변 제출 → 다음 질문
POST /interview/generate     # 최종 글 생성
```

### Case Study 카드
```
GET  /cards/{slug}           # 카드 조회 (공개)
GET  /posts/{id}/card        # 해당 글의 카드
POST /posts/{id}/card/regenerate  # 카드 재생성
GET  /cards/{slug}/download  # PDF/이미지 다운로드
```

---

## 10. MVP 범위 (명확화)

### 포함 ✅
- 글 작성 (4가지 모드)
- AI 인터뷰 모드
- AI 구조화
- 검색
- 사례 열람
- 익명성 레벨 시스템
- 회사 이메일 인증
- 기여자 등급 시스템
- 포인트 (Karma)
- "도움됐어요" 기능
- Crisis Case Study 카드 생성
- 기본 리더보드

### 제외 ❌
- 결제/프리미엄 구독
- 추천 알고리즘 고도화
- 실시간 토론/댓글
- 수익 쉐어
- 채용 연결
- GitHub/LinkedIn OAuth (Phase 2)

---

## 11. 성공 지표 (MVP)

### 핵심 지표
| 지표 | 목표 | 측정 방법 |
|------|------|----------|
| 작성된 사례 수 | 50개 (4주 내) | DB count |
| AI 인터뷰 완료율 | 70%+ | 시작 대비 완료 |
| CTO/리드 재방문율 | 30%+ (7일) | GA 코호트 |
| 검색 사용률 | 60%+ | 로그인 세션 중 검색 수행 비율 |
| "도움됐어요" 비율 | 20%+ | 열람 대비 반응 |
| Case Study 카드 공유 | 10%+ | 생성 대비 외부 공유 |

### 정성 지표
- 작성자 인터뷰: "경력 자산화 느낌이 드는가?"
- CTO 인터뷰: "의사결정에 실제 도움이 되는가?"

---

## 12. 향후 확장

### Phase 2
- GitHub/LinkedIn OAuth
- 수익 쉐어 프로그램
- 채용 연결 기능
- 댓글/토론 기능

### Phase 3
- 의사결정 시뮬레이터
- 기업 전용 대시보드
- 리포트 자동 생성
- 프리미엄 구독

---

## 13. 개발 우선순위

### Sprint 1 (Week 1-2)
1. 데이터 모델 구현
2. 기본 인증 (이메일)
3. 회사 이메일 인증

### Sprint 2 (Week 3-4)
4. AI 인터뷰 모드
5. 글 작성 UX (4가지 모드)
6. AI 구조화

### Sprint 3 (Week 5-6)
7. 포인트/등급 시스템
8. Case Study 카드 생성
9. 검색 UX

### Sprint 4 (Week 7-8)
10. 리더보드
11. 프로필 페이지
12. 외부 공유 기능
13. QA 및 버그 수정

---

## 14. 용어 정의 (신규)

| 용어 | 정의 |
|------|------|
| 위기 (Crisis) | 프로젝트/서비스의 실패, 장애, 심각한 문제 상황 |
| Crisis Case Study | 위기 경험을 구조화한 포트폴리오용 카드 |
| Karma | 플랫폼 기여도를 나타내는 포인트 |
| Verified Developer | 회사 이메일로 인증된 실제 개발자 |
| 익명성 레벨 | 공개 정보 범위를 결정하는 3단계 설정 |

---

## 15. 리스크 및 대응 (신규)

| 리스크 | 영향 | 대응 방안 |
|--------|------|----------|
| 초기 콘텐츠 부족 | 높음 | 팀 직접 작성 10개 + 개발자 커뮤니티 인터뷰 |
| AI 인터뷰 품질 저하 | 중간 | 프롬프트 지속 개선, 사용자 피드백 수집 |
| 허위/저품질 사례 | 중간 | 이메일 인증 필수화, 신고 기능 |
| 익명 악용 | 낮음 | 회사 비방 금지 가이드라인, 모더레이션 |

---

## 변경 이력

| 버전 | 날짜 | 변경 내용 |
|------|------|----------|
| v1 | - | 초기 버전 |
| v2 | 2025-01-30 | 인센티브 설계 반영 (경력 자산화, 익명성+검증, 명성 시스템, 작성 허들 낮추기) |
