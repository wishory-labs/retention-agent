"""
explainer — Sub-agent 4
=========================

역할: 모든 중간 결과를 종합해 채용 담당자가 이해할 수 있는 한국어 리포트 생성.

리포트 섹션:
    1. 요약 (한 문장 권고)
    2. R/A/S 점수 + 근거 (evidence)
    3. 90일 리스크 요인
    4. 채용 시 온보딩 집중 포인트
    5. (선택) 면접 추가 질문 제안

Day 1 리팩토링 TODO:
    - Nemotron 으로 Markdown 리포트 생성
    - 부산·울산·경남 제조업 어투 (tone-of-voice guide 별도 파일)
    - Streamlit 에 리포트 렌더링 통합
"""

from typing import Any


def explain(
    candidate: dict[str, Any],
    ras_scores: dict[str, Any],
    retention: dict[str, Any],
) -> str:
    """Day 1 구현 예정. Return: Markdown 한국어 리포트."""
    raise NotImplementedError("Day 1 구현 예정")
