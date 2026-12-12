INTENT_ROUTE_MAP = {
    "ORDER_STATUS": "ORDER_LOOKUP",
    "CANCEL_ORDER": "CANCELLATION_CHECK",
    "REQUEST_REFUND": "REFUND_PROCESSING",

    "RETURN_POLICY": "KNOWLEDGE_RETRIEVAL",
    "REFUND_POLICY": "KNOWLEDGE_RETRIEVAL",
    "CANCELLATION_POLICY": "KNOWLEDGE_RETRIEVAL",
    "DELIVERY_POLICY": "KNOWLEDGE_RETRIEVAL",
    "PAYMENT_POLICY": "KNOWLEDGE_RETRIEVAL",

    "PAYMENT_ISSUE": "PAYMENT_INVESTIGATION",
    "DELIVERY_ISSUE": "DELIVERY_INVESTIGATION",

    "HUMAN_SUPPORT": "HUMAN_ESCALATION",
    "GREETING": "GENERAL_RESPONSE",
}


def route_intents(intents: list):
    routes = []
    seen_routes = set()

    for intent in intents:
        route = INTENT_ROUTE_MAP.get(intent, "CLARIFICATION")

        if route not in seen_routes:
            routes.append(route)
            seen_routes.add(route)

    return routes