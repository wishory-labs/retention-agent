"""
ras_scoring — Sub-agent 2
===========================

역할: signal_extraction 결과를 입력으로 받아 R/A/S 3축을 0~10점으로 스코어링.

R — Reliability (신뢰성): 장기 근속 가능성
A — Ability (직무능력): 실제 작업 수행 능력
S — Safety (안전의식): 현장 안전 문화 적합도

Day 1 리팩토링 TODO:
    - 프롬프트 엔지니어링 (ui/app.py 의 RAS_PROMPT 를 출발점으로)
    - Chain-of-Thought → 점수만 뽑는 게 아니라 evidence 포함
    - Nemotron Super 49B 로 reasoning, Nemotron Nano 로 fallback
"""

from typing import Any


def score_candidate(signals: dict[str, Any]) -> dict[str, Any]:
    """Day 1 구현 예정."""
    raise NotImplementedError("Day 1 구현 예정")
