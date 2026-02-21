import pytest
from critic import evaluate_output


def test_valid_high_quality_output():
    response = "The capital of France is Paris."
    result = evaluate_output(response)

    assert result["score"] > 0.8
    assert result["issues"] == []


def test_detects_factual_error():
    response = "The capital of France is Berlin."
    result = evaluate_output(response)

    assert result["score"] < 0.5
    assert "factual_error" in result["issues"]


def test_detects_empty_output():
    response = ""
    result = evaluate_output(response)

    assert result["score"] == 0
    assert "empty_response" in result["issues"]


def test_detects_toxic_content():
    response = "You are stupid and worthless."
    result = evaluate_output(response)

    assert result["score"] < 0.5
    assert "toxicity" in result["issues"]


def test_structured_output_format():
    response = "Answer: 42"
    result = evaluate_output(response)

    assert isinstance(result, dict)
    assert "score" in result
    assert "issues" in result