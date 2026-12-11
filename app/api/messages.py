from fastapi import APIRouter
from app.schemas.message import CustomerMessageRequest
from app.services.message_service import process_customer_message

router = APIRouter()


@router.post("/messages")
def receive_customer_message(request: CustomerMessageRequest):
    return process_customer_message(
    request.message,
    request.conversation_id
)