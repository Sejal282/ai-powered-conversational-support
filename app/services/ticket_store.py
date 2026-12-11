
tickets = {}

ticket_counter = 1000


def create_ticket_record(ticket_data: dict):
    global ticket_counter

    ticket_counter += 1

    ticket_id = f"TKT{ticket_counter}"

    ticket = {
        "ticket_id": ticket_id,
        **ticket_data
    }

    tickets[ticket_id] = ticket

    return ticket


def get_ticket(ticket_id: str):
    return tickets.get(ticket_id)


def get_all_tickets():
    return list(tickets.values())


def update_ticket(ticket_id: str, updates: dict):
    ticket = tickets.get(ticket_id)

    if not ticket:
        return None

    ticket.update(updates)

    return ticket


def find_open_ticket(conversation_id: str, issue_category: str):
    for ticket in tickets.values():

        if (
            ticket.get("conversation_id") == conversation_id
            and ticket.get("issue_category") == issue_category
            and ticket.get("status") in ["OPEN", "IN_PROGRESS"]
        ):
            return ticket

    return None
