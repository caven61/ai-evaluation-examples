"""Run a local summary of the synthetic pairwise evaluation example."""

from __future__ import annotations

import json
from pathlib import Path

from ai_evaluation_examples.evaluator import summarize_evaluation


def main() -> None:
    case_path = Path(__file__).with_name("pairwise_comparison.json")
    record = json.loads(case_path.read_text(encoding="utf-8"))
    summary = summarize_evaluation(record)

    print("AI Evaluation Examples - dry run")
    print(f"Preferred response: {summary['preferred_response']}")
    print(
        "Average scores: "
        f"A={summary['average_scores']['response_a']:.2f}, "
        f"B={summary['average_scores']['response_b']:.2f}"
    )
    print(f"Escalation required: {summary['escalation_required']}")
    print(f"Critical error: {summary['critical_error']}")
    print(f"Rationale: {summary['rationale']}")


if __name__ == "__main__":
    main()
