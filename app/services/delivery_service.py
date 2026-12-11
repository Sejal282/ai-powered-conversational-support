
def investigate_delivery(order_details: dict):
    if not order_details:
        return {
            "investigation_status": "ORDER_NOT_FOUND",
            "message": "The order could not be found.",
            "recommended_next_step": "VERIFY_ORDER_ID"
        }

    order_status = order_details["status"].lower()

    if order_status == "delivered":
        return {
            "investigation_status": "MARKED_DELIVERED_NOT_RECEIVED",
            "message": (
                "The order is marked as delivered, "
                "but the customer reports not receiving it."
            ),
            "recommended_next_step": "VERIFY_DELIVERY_DETAILS"
        }

    elif order_status == "shipped":
        return {
            "investigation_status": "IN_TRANSIT",
            "message": "The order has been shipped and is in transit.",
            "recommended_next_step": "CHECK_SHIPMENT_PROGRESS"
        }

    elif order_status == "processing":
        return {
            "investigation_status": "NOT_SHIPPED",
            "message": "The order is still being processed.",
            "recommended_next_step": "CHECK_PROCESSING_DELAY"
        }

    return {
        "investigation_status": "UNKNOWN_STATUS",
        "message": "The order has an unrecognized delivery status.",
        "recommended_next_step": "MANUAL_REVIEW"
    }
