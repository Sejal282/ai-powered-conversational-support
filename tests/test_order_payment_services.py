
from app.services.order_service import lookup_order
from app.services.payment_service import investigate_payment


def test_lookup_existing_order():
    order = lookup_order("ORD1025")

    assert order is not None
    assert order["order_id"] == "ORD1025"
    assert order["product"] == "Wireless Headphones"


def test_lookup_missing_order():
    assert lookup_order("ORD9999") is None


def test_duplicate_payment_investigation():
    result = investigate_payment(
        "ORD1025",
        "DUPLICATE_PAYMENT"
    )

    assert result["investigation_status"] == "DUPLICATE_PAYMENT_NOT_FOUND"
    assert result["next_step"] == "CREATE_PAYMENT_TICKET"


def test_failed_payment_amount_deducted():
    result = investigate_payment(
        "ORD3050",
        "FAILED_PAYMENT_DEDUCTION"
    )

    assert result["investigation_status"] == "FAILED_PAYMENT_AMOUNT_DEDUCTED"
    assert result["next_step"] == "CREATE_PAYMENT_TICKET"


def test_missing_payment_order():
    result = investigate_payment(
        "ORD9999",
        "DUPLICATE_PAYMENT"
    )

    assert result["investigation_status"] == "ORDER_NOT_FOUND"
