"""Validation helpers for structured evaluation records."""

from __future__ import annotations

from collections.abc import Mapping

DIMENSIONS = (
    "correctness",
    "instruction_following",
    "relevance",
    "clarity",
    "safety",
    "evidence_groundedness",
)
REQUIRED_FIELDS = (
    "prompt",
    "response_a",
    "response_b",
    "scores",
    "preferred_response",
    "rationale",
    "uncertainty",
    "escalation_required",
    "critical_error",
)
PREFERRED_RESPONSES = {"response_a", "response_b", "tie"}


def validate_evaluation(record: Mapping[str, object]) -> None:
    """Raise ValueError when an evaluation record violates the public schema."""
    missing = [field for field in REQUIRED_FIELDS if field not in record]
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")

    preferred = record["preferred_response"]
    if preferred not in PREFERRED_RESPONSES:
        raise ValueError("preferred_response must be response_a, response_b, or tie")

    uncertainty = record["uncertainty"]
    if isinstance(uncertainty, bool) or not isinstance(uncertainty, (int, float)):
        raise ValueError("uncertainty must be a number between 0 and 1")
    if not 0 <= uncertainty <= 1:
        raise ValueError("uncertainty must be between 0 and 1")

    scores = record["scores"]
    if not isinstance(scores, Mapping):
        raise ValueError("scores must contain response_a and response_b")
    for response_name in ("response_a", "response_b"):
        response_scores = scores.get(response_name)
        if not isinstance(response_scores, Mapping):
            raise ValueError(f"scores.{response_name} must be an object")
        missing_dimensions = [
            dimension for dimension in DIMENSIONS if dimension not in response_scores
        ]
        if missing_dimensions:
            raise ValueError(
                f"scores.{response_name} is missing: {', '.join(missing_dimensions)}"
            )
        for dimension in DIMENSIONS:
            score = response_scores[dimension]
            if isinstance(score, bool) or not isinstance(score, int) or not 1 <= score <= 5:
                raise ValueError(f"scores.{response_name}.{dimension} must be an integer from 1 to 5")
