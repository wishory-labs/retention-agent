"""
signal_extraction — Sub-agent 1
=================================

역할: 후보자 raw 프로필(이력서/자소서/면접 답변)에서 행동 신호를 태깅한다.

Day 1 리팩토링 TODO:
    - NeMo Agent Toolkit의 Agent 클래스로 래핑
    - 출력 스키마: List[BehaviorSignal] (pydantic)
    - 신호 카테고리:
        * tenure_pattern        (이직 빈도/사유 패턴)
        * commitment_language   (자소서의 충성 vs 조건부 표현)
        * safety_attitude       (PPE/절차에 대한 언급 톤)
        * incident_history      (과거 사고/아차사고 언급)
        * ability_claims        (자기평가 vs 자격증 일치도)
"""

from typing import Any


def extract_signals(candidate: dict[str, Any]) -> dict[str, Any]:
    """Day 1 에 NIM 호출로 교체. 현재는 placeholder."""
    raise NotImplementedError("Day 1 구현 예정")
