
conversation_history = {}

conversation_context = {}


def add_customer_message(conversation_id: str, message: str):
    if conversation_id not in conversation_history:
        conversation_history[conversation_id] = []

    conversation_history[conversation_id].append({
        "role": "customer",
        "message": message
    })


def add_assistant_message(conversation_id: str, message: str):
    if conversation_id not in conversation_history:
        conversation_history[conversation_id] = []

    conversation_history[conversation_id].append({
        "role": "assistant",
        "message": message
    })


def get_conversation_history(conversation_id: str):
    return conversation_history.get(conversation_id, [])


def save_conversation_context(
    conversation_id: str,
    key: str,
    value: str
):
    if conversation_id not in conversation_context:
        conversation_context[conversation_id] = {}

    conversation_context[conversation_id][key] = value


def get_conversation_context(conversation_id: str):
    return conversation_context.get(conversation_id, {})
