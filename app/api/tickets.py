
from fastapi import APIRouter, HTTPException

from app.schemas.ticket import (
    SupportTicketRequest,
    TicketAssignmentRequest,
    TicketStatusUpdateRequest
)

from app.services.ticket_service import (
    create_support_ticket,
    assign_support_ticket,
    update_support_ticket_status
)

from app.services.ticket_store import (
    get_ticket,
    get_all_tickets
)


router = APIRouter()


@router.post("/tickets")
def create_ticket(request: SupportTicketRequest):
    return create_support_ticket(
        conversation_id=request.conversation_id,
        order_id=request.order_id,
        issue_category=request.issue_category,
        investigation_details=request.investigation_details
    )


@router.get("/tickets")
def list_tickets():
    return get_all_tickets()


@router.get("/tickets/{ticket_id}")
def retrieve_ticket(ticket_id: str):
    ticket = get_ticket(ticket_id)

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Support ticket not found."
        )

    return ticket


@router.patch("/tickets/{ticket_id}/assign")
def assign_ticket(
    ticket_id: str,
    request: TicketAssignmentRequest
):
    ticket = assign_support_ticket(
        ticket_id,
        request.agent_name
    )

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Support ticket not found."
        )

    return ticket


@router.patch("/tickets/{ticket_id}/status")
def update_ticket_status(
    ticket_id: str,
    request: TicketStatusUpdateRequest
):
    try:
        ticket = update_support_ticket_status(
            ticket_id,
            request.status
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Support ticket not found."
        )

    return ticket

