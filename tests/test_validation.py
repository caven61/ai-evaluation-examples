import copy
import json
from pathlib import Path

import pytest

from ai_evaluation_examples.validation import validate_evaluation


CASE_PATH = Path(__file__).parents[1] / "examples" / "pairwise_comparison.json"


def load_case() -> dict:
    return json.loads(CASE_PATH.read_text(encoding="utf-8"))


def test_valid_case_passes_validation():
    validate_evaluation(load_case())


def test_missing_required_field_is_rejected():
    record = load_case()
    del record["rationale"]
    with pytest.raises(ValueError, match="Missing required fields"):
        validate_evaluation(record)


def test_score_outside_range_is_rejected():
    record = copy.deepcopy(load_case())
    record["scores"]["response_a"]["clarity"] = 6
    with pytest.raises(ValueError, match="integer from 1 to 5"):
        validate_evaluation(record)


def test_uncertainty_outside_range_is_rejected():
    record = load_case()
    record["uncertainty"] = 1.1
    with pytest.raises(ValueError, match="between 0 and 1"):
        validate_evaluation(record)


def test_preferred_response_is_restricted():
    record = load_case()
    record["preferred_response"] = "response_c"
    with pytest.raises(ValueError, match="preferred_response"):
        validate_evaluation(record)
