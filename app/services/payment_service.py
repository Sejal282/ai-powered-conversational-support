
from app.services.order_database import ORDERS


PAYMENTS = {
    "ORD1025": {
        "order_id": "ORD1025",
        "payment_status": "SUCCESS",
        "amount": 2499,
        "payment_count": 1,
        "amount_deducted": True
    },
    "ORD2048": {
        "order_id": "ORD2048",
        "payment_status": "SUCCESS",
        "amount": 1499,
        "payment_count": 1,
        "amount_deducted": True
    },
    "ORD3050": {
        "order_id": "ORD3050",
        "payment_status": "FAILED",
        "amount": 999,
        "payment_count": 1,
        "amount_deducted": True
    }
}


def investigate_payment(order_id: str, issue_type: str):
    if order_id not in ORDERS:
        return {
            "investigation_status": "ORDER_NOT_FOUND",
            "issue_type": issue_type,
            "message": "The order could not be found.",
            "next_step": "VERIFY_ORDER_ID"
        }

    payment = PAYMENTS.get(order_id)

    if not payment:
        return {
            "investigation_status": "PAYMENT_RECORD_NOT_FOUND",
            "issue_type": issue_type,
            "message": "No payment record was found for this order.",
            "next_step": "MANUAL_REVIEW"
        }

    if issue_type == "DUPLICATE_PAYMENT":
        if payment["payment_count"] > 1:
            return {
                "investigation_status": "DUPLICATE_PAYMENT_DETECTED",
                "issue_type": issue_type,
                "order_id": order_id,
                "payment_details": payment,
                "message": (
                    "Multiple payment transactions were found "
                    "for this order."
                ),
                "next_step": "CREATE_PAYMENT_TICKET"
            }

        return {
            "investigation_status": "DUPLICATE_PAYMENT_NOT_FOUND",
            "issue_type": issue_type,
            "order_id": order_id,
            "payment_details": payment,
            "message": (
                "Only one payment transaction was found. "
                "Further verification may be required."
            ),
            "next_step": "CREATE_PAYMENT_TICKET"
        }

    elif issue_type == "FAILED_PAYMENT_DEDUCTION":
        if (
            payment["payment_status"] == "FAILED"
            and payment["amount_deducted"]
        ):
            return {
                "investigation_status": "FAILED_PAYMENT_AMOUNT_DEDUCTED",
                "issue_type": issue_type,
                "order_id": order_id,
                "payment_details": payment,
                "message": (
                    "The payment failed, but the payment record "
                    "shows that the amount was deducted."
                ),
                "next_step": "CREATE_PAYMENT_TICKET"
            }

        return {
            "investigation_status": "PAYMENT_REVIEW_REQUIRED",
            "issue_type": issue_type,
            "order_id": order_id,
            "payment_details": payment,
            "message": (
                "The payment records do not fully confirm "
                "the reported issue."
            ),
            "next_step": "CREATE_PAYMENT_TICKET"
        }

    return {
        "investigation_status": "UNKNOWN_PAYMENT_ISSUE",
        "issue_type": issue_type,
        "message": "The payment issue needs clarification.",
        "next_step": "ASK_FOR_CLARIFICATION"
    }

def detect_payment_issue_type(message: str):
    message = message.lower()

    duplicate_payment_phrases = [
        "charged twice",
        "got charged twice",
        "paid twice",
        "money deducted twice",
        "deducted twice",
        "double charged",
        "duplicate payment"
    ]

    failed_payment_phrases = [
        "payment failed but money deducted",
        "payment failed but money was deducted",
        "failed payment but amount deducted",
        "money deducted but payment failed",
        "amount was deducted",
        "money was deducted"
    ]

    if any(
        phrase in message
        for phrase in duplicate_payment_phrases
    ):
        return "DUPLICATE_PAYMENT"

    if any(
        phrase in message
        for phrase in failed_payment_phrases
    ):
        return "FAILED_PAYMENT_DEDUCTION"

    return "UNKNOWN_PAYMENT_ISSUE"
