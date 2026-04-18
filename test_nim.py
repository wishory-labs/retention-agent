"""
test_nim.py — NVIDIA NIM (Nemotron) 연결 Hello World
=====================================================

Day 0 첫 단계. Luke가 API 키 발급 후 가장 먼저 돌려볼 스크립트.
한국어 답변이 터미널에 출력되면 Step 2 성공.

실행:
    python test_nim.py

예상 오류 / 해결:
    - 401 Unauthorized        → .env 의 NVIDIA_API_KEY 오타 확인
    - 404 Model not found     → build.nvidia.com 에서 정확한 모델 ID 재확인
    - ModuleNotFoundError     → `pip install -r requirements.txt` 또는 venv 활성화
    - Connection error        → 방화벽/VPN 확인
"""

from __future__ import annotations

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

# ---------------------------------------------------------------
# 1. 환경 변수 로드
# ---------------------------------------------------------------
load_dotenv()

API_KEY = os.getenv("NVIDIA_API_KEY")
BASE_URL = os.getenv("NIM_BASE_URL", "https://integrate.api.nvidia.com/v1")
MODEL = os.getenv("NIM_MODEL", "nvidia/llama-3.3-nemotron-super-49b-v1")

if not API_KEY or API_KEY.startswith("nvapi-여기에"):
    print("❌ NVIDIA_API_KEY 가 설정되지 않았습니다.")
    print("   .env 파일을 생성하고 build.nvidia.com 에서 발급받은 키를 넣어주세요.")
    print("   예: NVIDIA_API_KEY=nvapi-xxxxxxxxxxxxxxxxxxxx")
    sys.exit(1)


# ---------------------------------------------------------------
# 2. NIM 클라이언트 초기화 (OpenAI-compatible)
# ---------------------------------------------------------------
client = OpenAI(base_url=BASE_URL, api_key=API_KEY)


# ---------------------------------------------------------------
# 3. 첫 호출 — 도메인 관련 테스트 프롬프트
# ---------------------------------------------------------------
PROMPT = (
    "당신은 부산-울산-경남 제조업 채용 컨설턴트입니다. "
    "한국 제조업 신입사원 90일 이탈을 막는 데 가장 중요한 3가지 행동 신호를 "
    "각각 한 문장으로 설명해주세요. 현장 실무 관점으로 답하세요."
)


def main() -> None:
    print("=" * 60)
    print(f"🧪 NIM Test  |  model = {MODEL}")
    print("=" * 60)
    print(f"→ Prompt: {PROMPT}\n")
    print("→ Calling Nemotron ...")

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": PROMPT}],
            temperature=0.3,
            max_tokens=500,
        )
    except Exception as exc:  # noqa: BLE001  (Day 0 친화적 에러 출력)
        print(f"\n❌ 호출 실패: {type(exc).__name__}: {exc}")
        print("\n🔧 Troubleshooting")
        print("   1) .env 의 NVIDIA_API_KEY 가 올바른지 확인")
        print("   2) build.nvidia.com 에서 이 모델이 살아있는지 확인:")
        print(f"      {MODEL}")
        print("   3) 크레딧이 남아있는지 build.nvidia.com 대시보드 확인")
        sys.exit(2)

    answer = response.choices[0].message.content
    usage = response.usage

    print("\n" + "─" * 60)
    print("✅ Nemotron 응답")
    print("─" * 60)
    print(answer)
    print("─" * 60)
    if usage is not None:
        print(
            f"📊 tokens — prompt: {usage.prompt_tokens} / "
            f"completion: {usage.completion_tokens} / "
            f"total: {usage.total_tokens}"
        )
    print("\n🎉 Step 2 통과 — Luke가 Nemotron 생태계에 진입한 순간입니다.")


if __name__ == "__main__":
    main()
