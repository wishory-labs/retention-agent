"""
retention_predictor — Sub-agent 3
===================================

역할: R/A/S 점수 + 원본 signal 을 종합하여 90일 근속 확률 예측.

출력:
    - likelihood: HIGH / MEDIUM / LOW
    - confidence: 0.0 ~ 1.0
    - top_risks: 조기이직 유발 요인 상위 3개

Day 1 리팩토링 TODO:
    - Nemotron 으로 추론 (rule + LLM 결합)
    - eval set (candidates_v1.json 의 actual_retention_days) 로 caliberation
"""

from typing import Any


def predict_retention(ras_scores: dict[str, Any], signals: dict[str, Any]) -> dict[str, Any]:
    """Day 1 구현 예정."""
    raise NotImplementedError("Day 1 구현 예정")
