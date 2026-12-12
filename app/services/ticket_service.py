
from app.services.ticket_store import (
    create_ticket_record,
    find_open_ticket,
    update_ticket
)


def create_support_ticket(
    conversation_id: str,
    order_id: str,
    issue_category: str,
    investigation_details: dict
):
    existing_ticket = find_open_ticket(
        conversation_id,
        issue_category
    )

    if existing_ticket:
        return existing_ticket

    ticket_data = {
        "conversation_id": conversation_id,
        "order_id": order_id,
        "issue_category": issue_category,
        "priority": "HIGH",
        "status": "OPEN",
        "assigned_to": None,
        "investigation_details": investigation_details
    }

    return create_ticket_record(ticket_data)


def assign_support_ticket(ticket_id: str, agent_name: str):
    return update_ticket(
        ticket_id,
        {"assigned_to": agent_name}
    )


def update_support_ticket_status(ticket_id: str, status: str):
    allowed_statuses = [
        "OPEN",
        "IN_PROGRESS",
        "RESOLVED",
        "CLOSED"
    ]

    status = status.upper()

    if status not in allowed_statuses:
        raise ValueError("Invalid ticket status.")

    return update_ticket(
        ticket_id,
        {"status": status}
    )
