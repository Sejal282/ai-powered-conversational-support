
from app.services.delivery_verification_service import (
    start_delivery_verification,
    interpret_verification_response,
)


def test_start_delivery_verification():
    order = {"order_id": "ORD3050"}

    result = start_delivery_verification(order)

    assert result["verification_status"] == "WAITING_FOR_CUSTOMER"
    assert result["verification_step"] == "CHECK_NEARBY_LOCATIONS"
    assert result["order_id"] == "ORD3050"


def test_start_verification_without_order():
    result = start_delivery_verification(None)

    assert result["verification_status"] == "NOT_STARTED"
    assert result["verification_step"] == "ORDER_NOT_FOUND"


def test_customer_found_package_nearby():
    result = interpret_verification_response(
        "My neighbour has my package"
    )

    assert result["customer_response"] == "FOUND_NEARBY"
    assert result["verification_status"] == "RESOLVED"
    assert result["next_step"] == "CONFIRM_PACKAGE_RECEIPT"


def test_customer_checked_but_package_not_found():
    result = interpret_verification_response(
        "I checked with security, nobody has it"
    )

    assert result["customer_response"] == "CHECKED_NOT_FOUND"
    assert result["verification_status"] == "INVESTIGATION_REQUIRED"
    assert result["next_step"] == "ESCALATE_DELIVERY_ISSUE"


def test_customer_has_not_checked():
    result = interpret_verification_response("Not yet")

    assert result["customer_response"] == "NOT_CHECKED"
    assert result["verification_status"] == "WAITING_FOR_CUSTOMER"
    assert result["next_step"] == "WAIT_FOR_NEARBY_CHECK"


def test_customer_response_is_unclear():
    result = interpret_verification_response(
        "I am not sure"
    )

    assert result["customer_response"] == "UNKNOWN"
    assert result["next_step"] == "ASK_FOR_CLARIFICATION"


def test_customer_checked_but_result_unclear():
    result = interpret_verification_response(
        "I checked with my family"
    )

    assert result["customer_response"] == "CHECKED_RESULT_UNCLEAR"
    assert result["next_step"] == "ASK_VERIFICATION_RESULT"
