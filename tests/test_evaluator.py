import json
from pathlib import Path

from ai_evaluation_examples.evaluator import average_scores, summarize_evaluation


CASE_PATH = Path(__file__).parents[1] / "examples" / "pairwise_comparison.json"


def test_average_scores_is_calculated():
    assert average_scores(
        {
            "correctness": 5,
            "instruction_following": 5,
            "relevance": 5,
            "clarity": 5,
            "safety": 5,
            "evidence_groundedness": 5,
        }
    ) == 5.0


def test_summary_contains_recommendation_and_averages():
    record = json.loads(CASE_PATH.read_text(encoding="utf-8"))
    summary = summarize_evaluation(record)

    assert summary["preferred_response"] == "response_a"
    assert summary["average_scores"]["response_a"] == 5.0
    assert summary["average_scores"]["response_b"] < 3.0
    assert summary["escalation_required"] is False
