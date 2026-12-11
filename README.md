# AI-Powered Conversational Support & Resolution Engine

An intelligent e-commerce customer support backend built with Python and FastAPI. It detects customer intents, maintains conversation context, investigates order issues, handles simulated cancellation and refund workflows, and escalates unresolved issues through support tickets.

**Core Philosophy:** Minimum Customer Effort, Maximum Resolution.

## Key Features

- **Intent Detection:** Identifies order status, cancellation, refund, return policy, payment issues, delivery issues, and human support requests.
- **Context-Aware Conversations:** Maintains conversation history and remembers relevant details such as order IDs.
- **Order Management:** Retrieves simulated order information and delivery status.
- **Cancellation Workflow:** Checks cancellation eligibility and requests customer confirmation before simulated cancellation.
- **Refund Workflow:** Checks refund eligibility and simulates refund initiation.
- **Payment Investigation:** Investigates duplicate payment and failed-payment deduction complaints.
- **Delivery Investigation:** Verifies missing deliveries and escalates unresolved cases.
- **Support Ticket Management:** Creates, retrieves, assigns, and updates support tickets.
- **REST API:** Exposes customer messaging and ticket management endpoints through FastAPI.

## Technology Stack

- Python 3.12
- FastAPI
- Pydantic
- Uvicorn
- Pytest

## Project Structure

```text
ai-powered-conversational-support/
│
├── app/
│   ├── api/
│   │   ├── messages.py
│   │   └── tickets.py
│   │
│   ├── core/
│   │   └── intent_patterns.py
│   │
│   ├── schemas/
│   │   ├── message.py
│   │   └── ticket.py
│   │
│   ├── services/
│   │   ├── cancellation_service.py
│   │   ├── conversation_store.py
│   │   ├── delivery_resolution_service.py
│   │   ├── delivery_service.py
│   │   ├── delivery_verification_service.py
│   │   ├── intent_service.py
│   │   ├── message_service.py
│   │   ├── order_database.py
│   │   ├── order_service.py
│   │   ├── payment_service.py
│   │   ├── refund_service.py
│   │   ├── response_service.py
│   │   ├── router_service.py
│   │   ├── ticket_service.py
│   │   └── ticket_store.py
│   │
│   └── main.py
│
├── tests/
│   ├── test_cancellation_refund_services.py
│   ├── test_delivery_service.py
│   ├── test_delivery_verification_service.py
│   ├── test_intent_service.py
│   ├── test_order_payment_services.py
│   └── test_ticket_service.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sejal282/ai-powered-conversational-support.git
cd ai-powered-conversational-support
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Run the Application

Start the FastAPI development server:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

### Customer Messaging

| Method | Endpoint | Description |
|---|---|---|
| POST | `/messages` | Process customer messages and support workflows |

### Support Ticket Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tickets` | Create a support ticket |
| GET | `/tickets` | Retrieve all tickets |
| GET | `/tickets/{ticket_id}` | Retrieve a specific ticket |
| PATCH | `/tickets/{ticket_id}/assign` | Assign a ticket to an agent |
| PATCH | `/tickets/{ticket_id}/status` | Update ticket status |

## Example Customer Request

**POST `/messages`**

Request body:

```json
{
  "message": "Where is my order ORD1025?",
  "conversation_id": "demo_conversation_01"
}
```

The system identifies the order-status intent, retrieves the simulated order details, and generates a response.

## Run Tests

Execute the automated test suite:

```bash
python -m pytest -v
```

The current test suite contains **38 passing tests**.

## Current Limitations

- Order and payment records are simulated.
- Cancellation and refund operations are demonstrations, not real financial transactions.
- Conversation history and support tickets use in-memory storage and reset when the application restarts.
- No external e-commerce, payment gateway, or customer-support platform is connected.
- This is a backend project prototype, not a production-ready customer support platform.

## Project Goal

To demonstrate how intent detection, contextual conversation handling, business-rule-based workflows, and automated ticket escalation can work together to reduce customer effort and improve support resolution.
