
from app.services.intent_service import detect_intents
from app.services.router_service import route_intents


def test_order_status_intent():
    assert "ORDER_STATUS" in detect_intents(
        "Where is my order?"
    )


def test_cancellation_intent():
    assert "CANCEL_ORDER" in detect_intents(
        "I want to cancel my order"
    )


def test_refund_intent():
    assert "REQUEST_REFUND" in detect_intents(
        "I want a refund"
    )


def test_payment_intent():
    assert "PAYMENT_ISSUE" in detect_intents(
        "I was charged twice"
    )


def test_delivery_intent():
    assert "DELIVERY_ISSUE" in detect_intents(
        "My order shows delivered but I did not receive it"
    )


def test_human_support_intent():
    assert "HUMAN_SUPPORT" in detect_intents(
        "I want to talk to a human"
    )


def test_greeting_intent():
    assert "GREETING" in detect_intents("Hello")


def test_order_status_routes_correctly():
    assert "ORDER_LOOKUP" in route_intents(
        ["ORDER_STATUS"]
    )


def test_payment_routes_correctly():
    assert "PAYMENT_INVESTIGATION" in route_intents(
        ["PAYMENT_ISSUE"]
    )
