
def check_cancellation_eligibility(order_details: dict):
    if not order_details:
        return {
            "cancellation_status": "ORDER_NOT_FOUND",
            "eligible": False,
            "message": "The order could not be found.",
            "next_step": "VERIFY_ORDER_ID"
        }

    order_status = order_details["status"].lower()

    if order_status == "processing":
        return {
            "cancellation_status": "ELIGIBLE",
            "eligible": True,
            "message": (
                "The order can be cancelled because "
                "it is still being processed."
            ),
            "next_step": "CONFIRM_CANCELLATION"
        }

    elif order_status == "shipped":
        return {
            "cancellation_status": "NOT_ELIGIBLE",
            "eligible": False,
            "message": (
                "The order has already been shipped "
                "and cannot be cancelled."
            ),
            "next_step": "CONTACT_SUPPORT"
        }

    elif order_status == "delivered":
        return {
            "cancellation_status": "NOT_ELIGIBLE",
            "eligible": False,
            "message": (
                "The order has already been delivered. "
                "Please use the return process."
            ),
            "next_step": "START_RETURN"
        }

    return {
        "cancellation_status": "MANUAL_REVIEW",
        "eligible": False,
        "message": "The order status needs manual review.",
        "next_step": "CONTACT_SUPPORT"
    }


def cancel_order(order_details: dict):
    eligibility = check_cancellation_eligibility(order_details)

    if not eligibility["eligible"]:
        return {
            "cancellation_status": eligibility["cancellation_status"],
            "cancelled": False,
            "message": eligibility["message"]
        }

    # Update the simulated order record
    order_details["status"] = "Cancelled"

    return {
        "cancellation_status": "CANCELLED",
        "cancelled": True,
        "order_id": order_details["order_id"],
        "message": (
            f"Your order ({order_details['order_id']}) "
            "has been successfully cancelled."
        )
    }
