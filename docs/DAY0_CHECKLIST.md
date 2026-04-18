# Day 0 Checklist — Luke 기준

> **"2시간 투자"는 NVIDIA 생태계 익숙한 사람 기준.
> Luke는 처음이라 총 6~8시간 계획으로 잡고 갑니다.**

---

## 🎯 Day 0 최종 목표

월요일 밤까지 이 한 줄이 로컬에서 돌아가면 성공:

> **Streamlit UI에서 후보자 프로필 입력 → NIM으로 Nemotron 호출 → 점수 화면 출력**

---

## 티어 1 — 필수 (오늘 밤, 3시간)

| # | 작업 | 예상 시간 | 비고 |
|---|------|:---:|-----|
| 1 | Brev 계정 생성 + 무료 크레딧 확인 | 20분 | brev.dev |
| 2 | NVIDIA NIM 계정 + API 키 발급 | 20분 | build.nvidia.com |
| 3 | Nemotron 엔드포인트 첫 호출 | 30분 | `python test_nim.py` — Hello 받기만 해도 OK |
| 4 | 합성 후보자 프로필 20개 생성 | 60분 | ✅ **이미 `data/candidates_v1.json` 에 완료** |
| 5 | GitHub 리포에 푸시 + README 업데이트 | 30분 | 아래 "Git push" 섹션 참조 |

## 티어 2 — 강력 권장 (월요일 낮 이동 중 / 저녁, 3시간)

| # | 작업 | 예상 시간 | 비고 |
|---|------|:---:|-----|
| 1 | NeMo Agent Toolkit README + Quickstart | 90분 | https://github.com/NVIDIA/NeMo-Agent-Toolkit |
| 2 | Streamlit UI 스켈레톤 | 60분 | ✅ **`ui/app.py` 준비 완료. `streamlit run ui/app.py` 돌려보기** |
| 3 | OpenClaw README + 예제 1개 | 30분 | Build-a-Claw 부스 질문 정리 |

## 티어 3 — 여유 있으면 (월요일 저녁, 2시간)

| # | 작업 | 예상 시간 | 비고 |
|---|------|:---:|-----|
| 1 | Supabase 프로젝트 생성 + 스키마 | 60분 | `candidates`, `predictions` 테이블 |
| 2 | R 축 스코어링 프롬프트 튜닝 | 60분 | 프로필 1개 넣고 R 점수만 뽑기 |

---

## Git push (처음 한 번만)

```bash
cd retention-agent

git init
git branch -M main
git add .
git commit -m "Initial commit: RetentionAgent scaffold + 20 synthetic candidate profiles"

# wishory-labs 조직에 retention-agent 리포를 먼저 만든 뒤:
git remote add origin https://github.com/wishory-labs/retention-agent.git
git push -u origin main
```

**🚨 Push 전 반드시 확인**

- [ ] `.env` 파일이 **절대** 커밋되지 않는다 (`.gitignore` 에 포함되어 있음)
- [ ] `git status` 로 staged 파일 목록에 `.env` 가 **없음**을 확인
- [ ] GitHub 리포가 **Public** 으로 설정되어 있음 (NVIDIA 심사용)

---

## 자주 막히는 지점

### NIM 첫 호출에서 401 Unauthorized

→ `.env` 의 `NVIDIA_API_KEY` 오타. build.nvidia.com 에서 키 다시 복사해서 `nvapi-` 접두사까지 붙여넣기.

### `Model not found`

→ 모델명이 바뀌었을 수 있음. build.nvidia.com 에서 정확한 ID 다시 복사:
- 추천: `nvidia/llama-3.3-nemotron-super-49b-v1`
- 대안: `nvidia/nemotron-nano-9b-v2` (빠른 반복용)

### `ModuleNotFoundError: openai`

→ venv 활성화 안 됨. 다시:
```bash
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Streamlit 에서 JSON 파싱 실패

→ Nemotron이 ```json 블록으로 싸서 주는 경우. `ui/app.py` 의 `parse_json_lenient()` 가 이미 처리. 그래도 실패하면 → 프롬프트에 "설명 금지, JSON only" 강조 추가.

---

## Day 1 오전 우선순위

NVIDIA 웰컴 세션 끝나고 바로 할 일:

1. **NeMo Agent Toolkit 으로 리팩토링** — 현재 단일 호출을 4개 agent 분리
2. **R/A/S 프롬프트 엔지니어링** — 20개 프로필로 eval, score calibration
3. **Explainer 한국어 리포트** — Markdown 리포트 렌더링

**하지 말 것:**
- UI 재설계 (이미 작동함)
- Nemotron 모델 교체 (이미 연결됨)
- 새 데이터 추가 (20개로 충분)

→ Day 1 은 "1 → 10" 작업만.
