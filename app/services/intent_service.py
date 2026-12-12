import re

from app.core.intent_patterns import INTENT_PATTERNS


def normalize_message(message: str):
    message = message.lower()
    message = re.sub(r"[^\w\s']", "", message)
    return message.strip()


def detect_intent(message: str):
    intents = detect_intents(message)
    return intents[0]


def detect_intents(message: str, conversation_context=None):
    message = normalize_message(message)

    detected_intents = []

    # Prevent negative cancellation requests from being detected
    negative_cancellation = (
        "don't want to cancel" in message
        or "do not want to cancel" in message
    )

    for intent, patterns in INTENT_PATTERNS.items():

        if intent == "CANCEL_ORDER" and negative_cancellation:
            continue

        for pattern in patterns:

            if intent == "GREETING":
                if (
                    message == pattern
                    or message.startswith(pattern + " ")
                ):
                    detected_intents.append(intent)
                    break

            elif pattern in message:
                detected_intents.append(intent)
                break

    # Recognize order-related follow-up messages
    if conversation_context and conversation_context.get("order_id"):

        order_follow_up_phrases = [
            "when will it arrive",
            "when will it be delivered",
            "has it been shipped",
            "where is it now",
            "what is its status",
            "check its status",
            "track it",
            "when can i expect it",
        ]

        if any(
            phrase in message
            for phrase in order_follow_up_phrases
        ):
            if "ORDER_STATUS" not in detected_intents:
                detected_intents.append("ORDER_STATUS")

    if not detected_intents:
        return ["UNKNOWN"]

    return detected_intents