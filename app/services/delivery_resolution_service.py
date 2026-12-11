
def resolve_delivery_investigation(delivery_investigation: dict):
    if not delivery_investigation:
        return {
            "resolution_status": "NOT_STARTED",
            "action": "NO_INVESTIGATION_DATA",
            "message": "Delivery investigation data is missing."
        }

    recommended_next_step = delivery_investigation.get(
        "recommended_next_step"
    )

    if recommended_next_step == "VERIFY_DELIVERY_DETAILS":
        return {
            "resolution_status": "ACTION_REQUIRED",
            "action": "DELIVERY_VERIFICATION",
            "message": (
                "Delivery details need to be verified "
                "because the order is marked as delivered "
                "but the customer has not received it."
            )
        }

    elif recommended_next_step == "CHECK_SHIPMENT_PROGRESS":
        return {
            "resolution_status": "IN_PROGRESS",
            "action": "SHIPMENT_STATUS_CHECK",
            "message": (
                "The order is in transit. "
                "Shipment progress should be checked."
            )
        }

    elif recommended_next_step == "CHECK_PROCESSING_DELAY":
        return {
            "resolution_status": "ACTION_REQUIRED",
            "action": "PROCESSING_DELAY_CHECK",
            "message": (
                "The order has not shipped yet. "
                "Its processing status needs to be checked."
            )
        }

    elif recommended_next_step == "VERIFY_ORDER_ID":
        return {
            "resolution_status": "WAITING_FOR_CUSTOMER",
            "action": "ORDER_ID_VERIFICATION",
            "message": (
                "A valid order ID is required "
                "before the investigation can continue."
            )
        }

    return {
        "resolution_status": "MANUAL_REVIEW",
        "action": "UNKNOWN_INVESTIGATION_ACTION",
        "message": "The delivery issue requires manual review."
    }
