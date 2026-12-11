
import re

from app.services.order_database import ORDERS


def extract_order_id(message: str):
    pattern = r"\bORD\d+\b"

    match = re.search(pattern, message.upper())

    if match:
        return match.group()

    return None


def lookup_order(order_id: str):
    return ORDERS.get(order_id)
