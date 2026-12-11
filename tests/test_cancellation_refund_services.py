
from app.services.cancellation_service import (
    check_cancellation_eligibility,
)
from app.services.refund_service import (
    check_refund_eligibility,
)


def test_processing_order_is_eligible_for_cancellation():
    order = {
        "order_id": "ORD2048",
        "status": "Processing"
    }

    result = check_cancellation_eligibility(order)

    assert result["cancellation_status"] == "ELIGIBLE"
    assert result["eligible"] is True


def test_shipped_order_is_not_eligible_for_cancellation():
    order = {
        "order_id": "ORD1025",
        "status": "Shipped"
    }

    result = check_cancellation_eligibility(order)

    assert result["cancellation_status"] == "NOT_ELIGIBLE"
    assert result["eligible"] is False


def test_delivered_order_is_eligible_for_refund():
    order = {
        "order_id": "ORD3050",
        "status": "Delivered"
    }

    result = check_refund_eligibility(order)

    assert result["refund_status"] == "ELIGIBLE"


def test_processing_order_is_not_eligible_for_refund():
    order = {
        "order_id": "ORD2048",
        "status": "Processing"
    }

    result = check_refund_eligibility(order)

    assert result["refund_status"] == "NOT_ELIGIBLE"


def test_missing_order_refund():
    result = check_refund_eligibility(None)

    assert result["refund_status"] == "ORDER_NOT_FOUND"
