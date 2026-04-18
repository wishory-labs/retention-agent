"""
ui/app.py — RetentionAgent Streamlit UI
========================================

Day 0 목표 한 싸이클:
    후보자 선택 → Nemotron 호출 → R/A/S 결과 출력

실행:
    streamlit run ui/app.py

필요:
    - .env 에 NVIDIA_API_KEY 설정
    - data/candidates_v1.json 준비
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

# ---------------------------------------------------------------
# 환경 설정
# ---------------------------------------------------------------
load_dotenv()

API_KEY = os.getenv("NVIDIA_API_KEY", "")
BASE_URL = os.getenv("NIM_BASE_URL", "https://integrate.api.nvidia.com/v1")
MODEL = os.getenv("NIM_MODEL", "nvidia/llama-3.3-nemotron-super-49b-v1")

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "candidates_v1.json"


# ---------------------------------------------------------------
# 페이지 설정
# ---------------------------------------------------------------
st.set_page_config(
    page_title="RetentionAgent — 제조업 채용 의사결정 지원",
    page_icon="🏭",
    layout="wide",
)

st.title("🏭 RetentionAgent")
st.caption(
    "제조업 SME 채용 의사결정 지원 · "
    "Powered by **NVIDIA Nemotron** · Built with NeMo Agent Toolkit"
)


# ---------------------------------------------------------------
# 헬퍼
# ---------------------------------------------------------------
@st.cache_data
def load_candidates() -> list[dict[str, Any]]:
    if not DATA_PATH.exists():
        st.error(f"데이터 파일이 없습니다: {DATA_PATH}")
        st.stop()
    with DATA_PATH.open("r", encoding="utf-8") as fp:
        return json.load(fp)


def get_client() -> OpenAI:
    if not API_KEY or API_KEY.startswith("nvapi-여기에"):
        st.error(
            "❌ NVIDIA_API_KEY 가 설정되지 않았습니다.\n\n"
            "프로젝트 루트에 `.env` 파일을 만들고 "
            "`NVIDIA_API_KEY=nvapi-...` 를 넣어주세요."
        )
        st.stop()
    return OpenAI(base_url=BASE_URL, api_key=API_KEY)


RAS_PROMPT = """
당신은 부산-울산-경남 제조업 채용 전문가입니다.
다음 후보자 프로필을 분석하여 세 가지 축을 평가하세요.

평가 축 (각 0~10점):
1. **Reliability (신뢰성)** — 약속 이행, 장기 근속 의지, 조기이직 리스크
2. **Ability (직무능력)** — 용접 숙련도, 도면 이해, 작업 정확성
3. **Safety (안전의식)** — PPE 준수, 절차 엄수, 아차사고 보고 태도

추가로:
- 90일 근속 가능성 예측 (HIGH / MEDIUM / LOW)
- 채용 권고 (HIRE / CONDITIONAL / PASS)
- 조기 온보딩 시 집중해야 할 리스크 완화 포인트

반드시 아래 JSON 스키마로만 답하세요. 설명이나 주석 금지.

```json
{{
  "reliability": {{"score": 0-10, "evidence": "한국어 근거 2~3문장", "risk": "핵심 리스크 1문장"}},
  "ability": {{"score": 0-10, "evidence": "한국어 근거 2~3문장", "risk": "핵심 리스크 1문장"}},
  "safety": {{"score": 0-10, "evidence": "한국어 근거 2~3문장", "risk": "핵심 리스크 1문장"}},
  "retention_90d": {{"likelihood": "HIGH|MEDIUM|LOW", "confidence": 0.0-1.0, "top_risks": ["리스크1", "리스크2"]}},
  "hiring_recommendation": "HIRE|CONDITIONAL|PASS",
  "onboarding_suggestions": ["제안1", "제안2", "제안3"]
}}
```

후보자 프로필:
{candidate_json}
""".strip()


def parse_json_lenient(text: str) -> dict[str, Any] | None:
    """Nemotron이 ```json 블록으로 싸서 줄 수도 있으므로 양쪽 다 처리."""
    text = text.strip()
    if text.startswith("```"):
        text = text.split("```", 2)[-1]
        if text.lower().startswith("json"):
            text = text[4:]
        text = text.rsplit("```", 1)[0]
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None


def score_color(score: float) -> str:
    if score >= 8:
        return "🟢"
    if score >= 5:
        return "🟡"
    return "🔴"


# ---------------------------------------------------------------
# 메인 UI
# ---------------------------------------------------------------
candidates = load_candidates()

with st.sidebar:
    st.header("⚙️ 설정")
    st.text(f"Model: {MODEL}")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.2, 0.05)
    max_tokens = st.number_input("Max tokens", 500, 4000, 2000, 500)
    st.divider()
    st.caption(
        "Day 0 목표\n\n"
        "후보자 선택 → Nemotron 호출 → R/A/S 결과 출력 한 싸이클"
    )

col_select, col_profile = st.columns([1, 2])

with col_select:
    st.subheader("1️⃣ 후보자 선택")
    candidate_ids = [f"{c['candidate_id']} — {c['category_label']}" for c in candidates]
    selected_label = st.selectbox("후보자", candidate_ids)
    selected_id = selected_label.split(" — ")[0]
    selected = next(c for c in candidates if c["candidate_id"] == selected_id)

    st.metric("지원 직무", selected["target_job"])
    st.metric("지역", selected.get("region", "—"))
    st.metric("근무 이력", f"{len(selected['employment_history'])}개 회사")

with col_profile:
    st.subheader("2️⃣ 후보자 프로필 (raw)")
    with st.expander("JSON 전체 보기", expanded=False):
        st.json(selected)

    st.markdown("**주요 발췌**")
    st.markdown(f"> {selected['commitment_statement']}")
    st.markdown(f"**자격증**: {', '.join(selected.get('certifications', []))}")

st.divider()

# ---------------------------------------------------------------
# Nemotron 호출
# ---------------------------------------------------------------
st.subheader("3️⃣ Nemotron R/A/S 평가")

if st.button("🚀 Nemotron으로 평가 실행", type="primary", use_container_width=True):
    client = get_client()
    prompt = RAS_PROMPT.format(
        candidate_json=json.dumps(selected, ensure_ascii=False, indent=2)
    )

    with st.spinner("Nemotron이 추론 중..."):
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=int(max_tokens),
            )
            result_text = response.choices[0].message.content
        except Exception as exc:  # noqa: BLE001
            st.error(f"❌ Nemotron 호출 실패: {exc}")
            st.stop()

    result = parse_json_lenient(result_text)

    if result is None:
        st.warning("⚠️ JSON 파싱 실패 — 프롬프트 튜닝 필요")
        st.code(result_text)
        st.stop()

    # ── 스코어 카드
    st.markdown("### 📊 R / A / S 스코어")
    c1, c2, c3 = st.columns(3)
    for col, axis, ko in [
        (c1, "reliability", "Reliability (신뢰성)"),
        (c2, "ability", "Ability (직무능력)"),
        (c3, "safety", "Safety (안전의식)"),
    ]:
        block = result.get(axis, {})
        score = block.get("score", 0)
        col.metric(f"{score_color(score)} {ko}", f"{score} / 10")
        col.caption(block.get("evidence", ""))
        col.markdown(f"⚠️ **리스크**: {block.get('risk', '')}")

    st.divider()

    # ── 90일 예측
    retention = result.get("retention_90d", {})
    rec = result.get("hiring_recommendation", "—")
    color_map = {"HIRE": "success", "CONDITIONAL": "warning", "PASS": "error"}
    getattr(st, color_map.get(rec, "info"))(f"**채용 권고: {rec}**")

    col_r1, col_r2 = st.columns(2)
    with col_r1:
        st.metric("90일 근속 가능성", retention.get("likelihood", "—"))
        st.progress(float(retention.get("confidence", 0.0)))
        st.caption(f"confidence = {retention.get('confidence', 0):.2f}")
    with col_r2:
        st.markdown("**Top Risks**")
        for r in retention.get("top_risks", []):
            st.markdown(f"- {r}")

    st.divider()

    # ── 온보딩 제안
    st.markdown("### 🎯 온보딩 집중 포인트")
    for s in result.get("onboarding_suggestions", []):
        st.markdown(f"- {s}")

    # ── Ground truth 비교 (eval)
    with st.expander("🧪 (Eval) 실제 결과 vs 예측", expanded=False):
        st.write(
            {
                "ground_truth_category": selected["category_label"],
                "ground_truth_retention_days": selected["actual_retention_days"],
                "ground_truth_performance": selected["actual_performance"],
                "model_prediction": rec,
                "model_retention_likelihood": retention.get("likelihood"),
            }
        )

    with st.expander("📝 Raw Nemotron 응답", expanded=False):
        st.code(result_text, language="json")
else:
    st.info("▲ 위 버튼을 눌러 Nemotron 평가를 실행하세요.")
