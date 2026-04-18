# RetentionAgent

> **Behavior-Driven Hiring Intelligence for Manufacturing SMEs**
> NVIDIA Nemotron Developer Days Seoul 2026 · Hackathon Track A (Creative Agentic Systems)

부산-울산-경남 제조업 SME의 채용 의사결정을 지원하는 AI 에이전트. 이력서·면접 중심의 전통 스크리닝에서 행동 기반 신뢰성 평가로 전환하여 **신입 90일 이탈률(현재 40%+)** 을 낮추는 것이 목표.

---

## 1. 문제 정의

- 부산·울산·경남 제조업 중소기업의 신입 이탈률이 90일 내 40% 이상
- 현장 채용 담당자는 이력서·면접 답변에만 의존 → 재이직 리스크가 큰 후보자를 걸러내지 못함
- 행동 신호(신뢰성, 직무 능력, 안전의식)를 정량화한 의사결정 근거가 필요

## 2. 솔루션

**R/A/S 3축 스코어링** 을 수행하는 4개의 Nemotron 기반 sub-agent 파이프라인:

| Agent | 역할 |
|---|---|
| `signal_extraction` | 이력서 / 자소서 / 면접 답변에서 행동 신호 태깅 |
| `ras_scoring` | Reliability / Ability / Safety 3축 0~10점 스코어링 |
| `retention_predictor` | 90일 근속 확률 + 주요 리스크 요인 추출 |
| `explainer` | 채용 담당자용 한국어 리포트 + 온보딩 제안 생성 |

## 3. 아키텍처

```
        ┌─────────────────┐
        │ Streamlit UI    │  (Korean, 채용 담당자용)
        └────────┬────────┘
                 │
        ┌────────▼────────────────────────────────────┐
        │ NeMo Agent Toolkit Orchestrator             │
        │                                             │
        │  1) signal_extraction                       │
        │        ↓                                    │
        │  2) ras_scoring  (R / A / S, 0~10 + 근거)   │
        │        ↓                                    │
        │  3) retention_predictor (90-day likelihood) │
        │        ↓                                    │
        │  4) explainer  (KO report + onboarding)     │
        └────────┬────────────────────────────────────┘
                 │
        ┌────────▼────────┐     ┌──────────────────┐
        │ NVIDIA NIM      │     │ Supabase (eval)  │
        │ Nemotron        │     │ 20 synthetic ✓   │
        └─────────────────┘     └──────────────────┘
```

## 4. 기술 스택

- **Model**: `nvidia/llama-3.3-nemotron-super-49b-v1`, Nemotron-Nano (fallback)
- **Agent Framework**: NeMo Agent Toolkit
- **Inference**: NVIDIA NIM (build.nvidia.com)
- **Infra**: NVIDIA Brev (GPU), Supabase (eval store)
- **Backend**: Python 3.11, FastAPI, Pydantic
- **Frontend**: Streamlit (Korean UI)
- **Data Tooling**: NeMo Curator, OpenClaw

## 5. 프로젝트 구조

```
retention-agent/
├── agents/
│   ├── signal_extraction/    # 행동 신호 추출
│   ├── ras_scoring/          # R/A/S 3축 스코어링
│   ├── retention_predictor/  # 90일 근속 예측
│   └── explainer/            # 한국어 리포트 생성
├── data/
│   └── candidates_v1.json    # 합성 후보자 프로필 20개
├── ui/
│   └── app.py                # Streamlit 대시보드
├── tests/
├── docs/
│   └── DAY0_CHECKLIST.md     # Day 0 체크리스트
├── test_nim.py               # NIM 연결 Hello World
├── requirements.txt
├── .env.example
└── .gitignore
```

## 6. 빠른 시작 (Luke 기준)

### Step 1. 종속성 설치

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### Step 2. NVIDIA NIM API 키 발급

1. https://build.nvidia.com 접속 → `creatdo@gmail.com` 으로 가입
2. `nvidia/llama-3.3-nemotron-super-49b-v1` 모델 페이지 → **Get API Key**
3. 프로젝트 루트에 `.env` 파일 생성:

```bash
cp .env.example .env
# .env 열어서 NVIDIA_API_KEY 에 발급받은 키 붙여넣기
```

### Step 3. Nemotron 첫 호출 테스트

```bash
python test_nim.py
```

한국어 답변이 터미널에 출력되면 성공 ✓

### Step 4. Streamlit UI 실행

```bash
streamlit run ui/app.py
```

브라우저에서 `http://localhost:8501` → 후보자 선택 → **Nemotron으로 평가 실행** 클릭 → R/A/S 점수 출력

## 7. Day 0 목표 (월요일 밤까지)

**"Streamlit UI에서 후보자 프로필 입력 → NIM으로 Nemotron 호출 → 가짜 점수라도 화면에 출력"** 한 싸이클이 로컬에서 작동.

자세한 체크리스트는 [`docs/DAY0_CHECKLIST.md`](./docs/DAY0_CHECKLIST.md) 참조.

## 8. 해커톤 일정

- **Day 0 (오늘~월요일)**: 환경 세팅, NIM 연결, Streamlit 스켈레톤, 합성 프로필 20개
- **Day 1 (화요일)**: NeMo Agent Toolkit으로 리팩토링 → 4개 sub-agent 분리, R/A/S 프롬프트 엔지니어링
- **Day 2 (수요일)**: Explainer 한국어 리포트 + 20개 eval, 데모 영상, 최종 제출

## 9. 라이선스

MIT License (대회 종료 후 공개 예정)

---

**Team**: Wishory Lab (Individual · Solo)
**Contact**: Seunghwan (Luke) Lee — `creatdo@gmail.com`
**Track**: A — Creative Agentic Systems
