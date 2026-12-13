
from types import SimpleNamespace

import pytest

from app.services import gemini_service


def test_generate_gemini_response_success(monkeypatch):
    """Check that Gemini returns a clean text response."""

    class FakeModels:
        def generate_content(self, model, contents):
            assert model == "test-model"
            assert "refund" in contents.lower()

            return SimpleNamespace(
                text="Your refund takes 5 to 7 business days."
            )

    class FakeClient:
        models = FakeModels()

    monkeypatch.setenv("GEMINI_MODEL", "test-model")

    monkeypatch.setattr(
        gemini_service,
        "get_gemini_client",
        lambda: FakeClient()
    )

    result = gemini_service.generate_gemini_response(
        "Explain the refund timeline."
    )

    assert result == "Your refund takes 5 to 7 business days."


def test_generate_gemini_response_empty_result(monkeypatch):
    """Check that an empty Gemini response raises an error."""

    class FakeModels:
        def generate_content(self, model, contents):
            return SimpleNamespace(text=None)

    class FakeClient:
        models = FakeModels()

    monkeypatch.setattr(
        gemini_service,
        "get_gemini_client",
        lambda: FakeClient()
    )

    with pytest.raises(
        RuntimeError,
        match="Gemini returned an empty response"
    ):
        gemini_service.generate_gemini_response("Hello")


def test_generate_policy_response_uses_retrieved_policy(
    monkeypatch
):
    """Check that retrieved policy information is included in the prompt."""

    captured = {}

    def fake_generate_response(prompt):
        captured["prompt"] = prompt
        return "Refunds take 5 to 7 business days."

    monkeypatch.setattr(
        gemini_service,
        "generate_gemini_response",
        fake_generate_response
    )

    policies = [
        {
            "category": "Refund Policy",
            "content": (
                "Refunds are initiated after the returned "
                "product passes quality inspection."
            ),
            "relevance_score": 0.90,
        }
    ]

    result = gemini_service.generate_policy_response(
        "How long does a refund take?",
        policies
    )

    assert result == "Refunds take 5 to 7 business days."

    assert "Refund Policy" in captured["prompt"]
    assert "quality inspection" in captured["prompt"]
    assert "How long does a refund take?" in captured["prompt"]
    assert "using ONLY" in captured["prompt"]


def test_generate_policy_response_without_policies():
    """Check fallback when no relevant policies are retrieved."""

    result = gemini_service.generate_policy_response(
        "What is your refund policy?",
        []
    )

    assert "couldn't find a relevant support policy" in result
