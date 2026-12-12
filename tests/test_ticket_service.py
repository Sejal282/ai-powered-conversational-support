
from app.services.ticket_service import (
    create_support_ticket,
    assign_support_ticket,
    update_support_ticket_status,
)
from app.services.ticket_store import (
    get_ticket,
)


def test_create_support_ticket():
    ticket = create_support_ticket(
        conversation_id="test_conv_01",
        order_id="ORD1025",
        issue_category="PAYMENT_ISSUE",
        investigation_details={
            "customer_message": "I was charged twice"
        }
    )

    assert ticket["ticket_id"].startswith("TKT")
    assert ticket["order_id"] == "ORD1025"
    assert ticket["priority"] == "HIGH"
    assert ticket["status"] == "OPEN"


def test_prevent_duplicate_open_ticket():
    first_ticket = create_support_ticket(
        conversation_id="test_conv_02",
        order_id="ORD2048",
        issue_category="DELIVERY_ISSUE",
        investigation_details={}
    )

    second_ticket = create_support_ticket(
        conversation_id="test_conv_02",
        order_id="ORD2048",
        issue_category="DELIVERY_ISSUE",
        investigation_details={}
    )

    assert first_ticket["ticket_id"] == second_ticket["ticket_id"]


def test_assign_support_ticket():
    ticket = create_support_ticket(
        conversation_id="test_conv_03",
        order_id="ORD3050",
        issue_category="PAYMENT_ISSUE",
        investigation_details={}
    )

    updated_ticket = assign_support_ticket(
        ticket["ticket_id"],
        "Support Agent 1"
    )

    assert updated_ticket["assigned_to"] == "Support Agent 1"


def test_update_ticket_status():
    ticket = create_support_ticket(
        conversation_id="test_conv_04",
        order_id="ORD1025",
        issue_category="REFUND_ISSUE",
        investigation_details={}
    )

    updated_ticket = update_support_ticket_status(
        ticket["ticket_id"],
        "IN_PROGRESS"
    )

    assert updated_ticket["status"] == "IN_PROGRESS"


def test_reject_invalid_ticket_status():
    ticket = create_support_ticket(
        conversation_id="test_conv_05",
        order_id="ORD2048",
        issue_category="DELIVERY_ISSUE",
        investigation_details={}
    )

    try:
        update_support_ticket_status(
            ticket["ticket_id"],
            "INVALID"
        )
        assert False, "Expected ValueError for invalid status"
    except ValueError as error:
        assert str(error) == "Invalid ticket status."


def test_get_ticket():
    ticket = create_support_ticket(
        conversation_id="test_conv_06",
        order_id="ORD3050",
        issue_category="PAYMENT_ISSUE",
        investigation_details={}
    )

    retrieved_ticket = get_ticket(ticket["ticket_id"])

    assert retrieved_ticket is not None
    assert retrieved_ticket["ticket_id"] == ticket["ticket_id"]


def test_assign_nonexistent_ticket():
    result = assign_support_ticket(
        "TKT9999",
        "Support Agent 1"
    )

    assert result is None
