
import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


@pytest.mark.parametrize(
    "message, expected_intent, expected_policy",
    [
        (
            "How many days do I have to return a product?",
            "RETURN_POLICY",
            "Return Policy",
        ),
        (
            "How long does a refund take?",
            "REFUND_POLICY",
            "Refund Policy",
        ),
        (
            "Can I cancel an order after it has shipped?",
            "CANCELLATION_POLICY",
            "Cancellation Policy",
        ),
        (
            "My package says delivered but I cannot find it.",
            "DELIVERY_POLICY",
            "Delivery Policy",
        ),
        (
            "What happens if a payment fails but money is deducted?",
            "PAYMENT_POLICY",
            "Payment Policy",
        ),
    ],
)
def test_policy_question_api(
    message,
    expected_intent,
    expected_policy,
):
    response = client.post(
        "/messages",
        json={
            "message": message,
            "conversation_id": f"api_{expected_intent.lower()}",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert expected_intent in data["intents"]
    assert "KNOWLEDGE_RETRIEVAL" in data["routes"]
    assert expected_policy in data["assistant_response"]
    assert data["status"] == "processed"


def test_actual_payment_issue_uses_investigation_workflow():
    response = client.post(
        "/messages",
        json={
            "message": "I was charged twice for my order.",
            "conversation_id": "api_payment_issue_test",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "PAYMENT_ISSUE" in data["intents"]
    assert "PAYMENT_INVESTIGATION" in data["routes"]
    assert "KNOWLEDGE_RETRIEVAL" not in data["routes"]


def test_actual_cancellation_uses_cancellation_workflow():
    response = client.post(
        "/messages",
        json={
            "message": "I want to cancel my order.",
            "conversation_id": "api_cancellation_test",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "CANCEL_ORDER" in data["intents"]
    assert "CANCELLATION_CHECK" in data["routes"]
    assert "KNOWLEDGE_RETRIEVAL" not in data["routes"]

def test_policy_api_uses_fallback_when_gemini_fails(monkeypatch):
    from app.services import message_service

    def simulate_gemini_failure(question, policies):
        raise RuntimeError("Gemini quota exceeded")

    monkeypatch.setattr(
        message_service,
        "generate_policy_response",
        simulate_gemini_failure
    )

    response = client.post(
        "/messages",
        json={
            "message": "How long does a refund take?",
            "conversation_id": "gemini_fallback_test",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "REFUND_POLICY" in data["intents"]
    assert "KNOWLEDGE_RETRIEVAL" in data["routes"]
    assert "Refund Policy" in data["assistant_response"]
    assert "5 to 7 business days" in data["assistant_response"]
    assert data["status"] == "processed"
