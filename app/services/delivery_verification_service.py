
def start_delivery_verification(order_details: dict):
    if not order_details:
        return {
            "verification_status": "NOT_STARTED",
            "verification_step": "ORDER_NOT_FOUND",
            "question": "Please provide a valid order ID."
        }

    return {
        "verification_status": "WAITING_FOR_CUSTOMER",
        "verification_step": "CHECK_NEARBY_LOCATIONS",
        "order_id": order_details["order_id"],
        "question": (
            "Your order is marked as delivered, but you haven't received it. "
            "Have you checked with your family members, neighbours, "
            "or building security?"
        )
    }


def interpret_verification_response(message: str):
    message = message.lower().strip()
    message = message.replace("’", "'")
    message = " ".join(message.split())

    # Customer found the package nearby
    found_phrases = [
        "they have my order",
        "they received my order",
        "my neighbour has it",
        "my neighbor has it",
        "my neighbour has my package",
        "my neighbor has my package",
        "security has my package",
        "security has my order",
        "family member has it",
        "family has my package",
        "they have the package"
    ]

    if any(phrase in message for phrase in found_phrases):
        return {
            "customer_response": "FOUND_NEARBY",
            "verification_status": "RESOLVED",
            "next_step": "CONFIRM_PACKAGE_RECEIPT",
            "message": "The customer found the package nearby."
        }

    # Customer has not checked nearby locations yet
    not_checked_phrases = [
        "not yet",
        "haven't checked",
        "have not checked",
        "didn't check",
        "did not check",
        "will check"
    ]

    if (
        message == "no"
        or message in not_checked_phrases
        or any(phrase in message for phrase in not_checked_phrases)
        or message.startswith("no ")
    ):
        return {
            "customer_response": "NOT_CHECKED",
            "verification_status": "WAITING_FOR_CUSTOMER",
            "next_step": "WAIT_FOR_NEARBY_CHECK",
            "message": (
                "The customer has not checked nearby locations yet."
            )
        }

    # Customer checked, but nobody has the package
    not_found_phrases = [
        "no one has it",
        "nobody has it",
        "no one has the package",
        "nobody has the package",
        "no one has my package",
        "nobody has my package",
        "they don't have it",
        "they do not have it",
        "they don't have the package",
        "they do not have the package",
        "couldn't find it",
        "could not find it",
        "couldn't find my package",
        "could not find my package",
        "couldn't find the package",
        "could not find the package",
        "unable to find my package",
        "unable to find the package",
        "not there",
        "still missing",
        "not received it",
        "haven't received my package",
        "have not received my package",
        "package was not found",
        "package is missing"
    ]

    if any(phrase in message for phrase in not_found_phrases):
        return {
            "customer_response": "CHECKED_NOT_FOUND",
            "verification_status": "INVESTIGATION_REQUIRED",
            "next_step": "ESCALATE_DELIVERY_ISSUE",
            "message": (
                "The customer checked nearby locations, "
                "but the package was not found."
            )
        }

    checked_phrases = [
        "i checked",
        "i have checked",
        "i asked",
        "i already checked",
        "checked with",
        "asked my neighbour",
        "asked my neighbor",
        "asked security"
    ]

    if any(phrase in message for phrase in checked_phrases):
        return {
            "customer_response": "CHECKED_RESULT_UNCLEAR",
            "verification_status": "WAITING_FOR_CUSTOMER",
            "next_step": "ASK_VERIFICATION_RESULT",
            "message": "Please clarify whether anyone has your package."
        }

    return {
        "customer_response": "UNKNOWN",
        "verification_status": "WAITING_FOR_CUSTOMER",
        "next_step": "ASK_FOR_CLARIFICATION",
        "message": "The customer's verification response is unclear."
    }
