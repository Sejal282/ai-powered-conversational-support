
from pydantic import BaseModel


class SupportTicketRequest(BaseModel):
    conversation_id: str
    order_id: str
    issue_category: str
    investigation_details: dict


class TicketAssignmentRequest(BaseModel):
    agent_name: str


class TicketStatusUpdateRequest(BaseModel):
    status: str
