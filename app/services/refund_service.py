
def check_refund_eligibility(order_details: dict):
    if not order_details:
        return {
            "refund_status": "ORDER_NOT_FOUND",
            "eligible": False,
            "message": "The order could not be found.",
            "next_step": "VERIFY_ORDER_ID"
        }

    order_status = order_details["status"].lower()

    if order_status == "delivered":
        return {
            "refund_status": "ELIGIBLE",
            "eligible": True,
            "message": (
                "The delivered order is eligible "
                "for refund review."
            ),
            "next_step": "PROCESS_REFUND"
        }

    elif order_status == "cancelled":
        return {
            "refund_status": "ELIGIBLE",
            "eligible": True,
            "message": (
                "The cancelled order is eligible "
                "for refund processing."
            ),
            "next_step": "PROCESS_REFUND"
        }

    elif order_status == "shipped":
        return {
            "refund_status": "NOT_ELIGIBLE",
            "eligible": False,
            "message": (
                "The order has already been shipped. "
                "Please follow the return process before "
                "requesting a refund."
            ),
            "next_step": "START_RETURN"
        }

    elif order_status == "processing":
        return {
            "refund_status": "NOT_ELIGIBLE",
            "eligible": False,
            "message": (
                "The order is still being processed. "
                "Please use the cancellation process first."
            ),
            "next_step": "CANCEL_ORDER"
        }

    return {
        "refund_status": "MANUAL_REVIEW",
        "eligible": False,
        "message": "The order status needs manual review.",
        "next_step": "CONTACT_SUPPORT"
    }


def process_refund(order_details: dict):
    eligibility = check_refund_eligibility(order_details)

    if not eligibility["eligible"]:
        return {
            "refund_status": eligibility["refund_status"],
            "processed": False,
            "message": eligibility["message"]
        }

    return {
        "refund_status": "REFUND_INITIATED",
        "processed": True,
        "order_id": order_details["order_id"],
        "message": (
            f"A refund has been initiated for order "
            f"({order_details['order_id']})."
        )
    }
