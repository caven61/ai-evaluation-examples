"""Deterministic summaries for already-scored evaluation records."""

from __future__ import annotations

from collections.abc import Mapping

from .validation import DIMENSIONS, validate_evaluation


def average_scores(scores: Mapping[str, int]) -> float:
    """Return the arithmetic mean of the six rubric dimensions."""
    return round(sum(scores[dimension] for dimension in DIMENSIONS) / len(DIMENSIONS), 2)


def summarize_evaluation(record: Mapping[str, object]) -> dict[str, object]:
    """Validate a record and return a compact, deterministic summary."""
    validate_evaluation(record)
    scores = record["scores"]
    assert isinstance(scores, Mapping)
    response_a_scores = scores["response_a"]
    response_b_scores = scores["response_b"]
    assert isinstance(response_a_scores, Mapping)
    assert isinstance(response_b_scores, Mapping)

    return {
        "preferred_response": record["preferred_response"],
        "average_scores": {
            "response_a": average_scores(response_a_scores),
            "response_b": average_scores(response_b_scores),
        },
        "rationale": record["rationale"],
        "uncertainty": record["uncertainty"],
        "escalation_required": record["escalation_required"],
        "critical_error": record["critical_error"],
    }
