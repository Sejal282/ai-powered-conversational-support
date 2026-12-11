
def generate_response(
    routes: list,
    order_details: dict = None,
    order_id: str = None,
    delivery_investigation: dict = None
):
    # Handle delivery investigation
    if "DELIVERY_INVESTIGATION" in routes:

        if not order_details:
            if order_id:
                return (
                    f"I couldn't find an order with ID {order_id}. "
                    "Please check the order ID and provide the correct one "
                    "so I can continue investigating."
                )

            return (
                "I'm sorry you haven't received your order. "
                "Please share your order ID so I can investigate."
            )

        investigation_status = (
            delivery_investigation.get("investigation_status")
            if delivery_investigation else None
        )

        if investigation_status == "MARKED_DELIVERED_NOT_RECEIVED":
            return (
                f"Your order ({order_details['order_id']}) is marked "
                "as delivered. However, I understand you haven't received it. "
                "I'll help you investigate this delivery issue."
            )

        elif investigation_status == "IN_TRANSIT":
            return (
                f"Your order ({order_details['order_id']}) has been shipped "
                "and is currently in transit. "
                f"Expected delivery is {order_details['expected_delivery']}. "
                "I'll help you check this delivery issue."
            )

        elif investigation_status == "NOT_SHIPPED":
            return (
                f"Your order ({order_details['order_id']}) is still being "
                "processed and has not shipped yet. "
                f"Expected delivery is {order_details['expected_delivery']}."
            )

        return (
            f"I found your order ({order_details['order_id']}), "
            "but its delivery status needs further investigation."
        )

    # Handle order lookup
    if "ORDER_LOOKUP" in routes:

        if order_details:
            status = order_details["status"].lower()

            if status == "shipped":
                status_message = "has been shipped"

            elif status == "processing":
                status_message = "is currently being processed"

            elif status == "delivered":
                status_message = "has been delivered"

            else:
                status_message = f"has status: {status}"

            return (
                f"Your {order_details['product']} order "
                f"({order_details['order_id']}) "
                f"{status_message}. "
                f"Expected delivery is "
                f"{order_details['expected_delivery']}."
            )

        if order_id:
            return (
                f"I couldn't find an order with ID {order_id}. "
                "Please check the order ID and try again."
            )

        return "Sure! Please share your order ID so I can check it."

    # Handle greetings
    if "GENERAL_RESPONSE" in routes:
        return "Hello! How can I help you today?"

    # Handle unknown messages
    return (
        "I'm sorry, I didn't fully understand your request. "
        "Could you please provide a little more detail?"
    )
