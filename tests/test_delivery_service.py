
from app.services.delivery_service import investigate_delivery


def test_delivered_order_not_received():
    order = {
        "order_id": "ORD3050",
        "status": "Delivered"
    }

    result = investigate_delivery(order)

    assert result["investigation_status"] == "MARKED_DELIVERED_NOT_RECEIVED"
    assert result["recommended_next_step"] == "VERIFY_DELIVERY_DETAILS"


def test_shipped_order_in_transit():
    order = {
        "order_id": "ORD1025",
        "status": "Shipped"
    }

    result = investigate_delivery(order)

    assert result["investigation_status"] == "IN_TRANSIT"
    assert result["recommended_next_step"] == "CHECK_SHIPMENT_PROGRESS"


def test_processing_order():
    order = {
        "order_id": "ORD2048",
        "status": "Processing"
    }

    result = investigate_delivery(order)

    assert result["investigation_status"] == "NOT_SHIPPED"
    assert result["recommended_next_step"] == "CHECK_PROCESSING_DELAY"


def test_missing_order():
    result = investigate_delivery(None)

    assert result["investigation_status"] == "ORDER_NOT_FOUND"
    assert result["recommended_next_step"] == "VERIFY_ORDER_ID"


def test_unknown_order_status():
    order = {
        "order_id": "ORD9999",
        "status": "Unknown"
    }

    result = investigate_delivery(order)

    assert result["investigation_status"] == "UNKNOWN_STATUS"
    assert result["recommended_next_step"] == "MANUAL_REVIEW"

