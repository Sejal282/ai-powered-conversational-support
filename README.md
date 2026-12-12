# AI-Powered Conversational Support & Resolution Engine

An intelligent e-commerce customer support backend built with Python and FastAPI. The system detects customer intents, maintains conversation context, investigates order and payment issues, retrieves relevant support policies, handles simulated cancellation and refund workflows, and escalates customer requests through a support ticket management system.

**Core Philosophy: Minimum Customer Effort, Maximum Resolution.**

## Key Features

- **Intent Detection:** Identifies customer requests involving order status, cancellation, refunds, returns, payments, delivery issues, and human support.
- **Intent-Based Routing:** Routes detected intents to the appropriate business workflow.
- **Context-Aware Conversations:** Maintains conversation history and remembers relevant details such as order IDs and pending actions.
- **Order Management:** Retrieves simulated order information and delivery status.
- **Cancellation Workflow:** Checks cancellation eligibility and requests customer confirmation before processing a simulated cancellation.
- **Refund Workflow:** Checks refund eligibility and simulates refund processing.
- **Payment Investigation:** Investigates duplicate payment complaints and failed payments where money was deducted.
- **Delivery Investigation:** Handles missing delivery complaints and supports delivery verification and resolution workflows.
- **Policy Retrieval:** Retrieves relevant support policies from a local knowledge base using semantic retrieval.
- **Human Support Escalation:** Creates support tickets when customers request assistance from a human agent.
- **Ticket Management:** Supports ticket creation, retrieval, agent assignment, duplicate prevention, and status updates.
- **REST API:** Exposes customer messaging and ticket management functionality through FastAPI.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend development |
| FastAPI | REST API development |
| Pydantic | Request and response validation |
| Uvicorn | ASGI application server |
| FastEmbed | Text embedding and semantic retrieval |
| NumPy | Numerical operations |
| Pytest | Automated testing |
| HTTPX | API testing |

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
│   │   ├── intent_patterns.py
│   │   └── router_service.py
│   │
│   ├── knowledge_base/
│   │   ├── __init__.py
│   │   └── policies.py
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
│   │   ├── policy_retrieval_service.py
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
│   ├── test_message_api.py
│   ├── test_order_payment_services.py
│   ├── test_policy_retrieval_service.py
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

### 2. Create a virtual environment

```bash
python3.12 -m venv .venv
```

### 3. Activate the virtual environment

macOS / Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

## Run the Application

Start the FastAPI development server:

```bash
python -m uvicorn app.main:app --reload
```

The application will be available at:

- API: http://127.0.0.1:8000
- Interactive API documentation: http://127.0.0.1:8000/docs
- Alternative API documentation: http://127.0.0.1:8000/redoc

## API Endpoints

### Health and Application

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application root |
| GET | `/health` | Health check |

### Customer Messaging

| Method | Endpoint | Description |
|---|---|---|
| POST | `/messages` | Process customer messages and execute relevant support workflows |

### Support Ticket Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tickets` | Create a support ticket |
| GET | `/tickets` | Retrieve all support tickets |
| GET | `/tickets/{ticket_id}` | Retrieve a specific ticket |
| PATCH | `/tickets/{ticket_id}/assign` | Assign a ticket to a support agent |
| PATCH | `/tickets/{ticket_id}/status` | Update ticket status |

### Supported Ticket Statuses

- `OPEN`
- `IN_PROGRESS`
- `RESOLVED`
- `CLOSED`

## Example Customer Interaction

### Request

**POST `/messages`**

```json
{
  "message": "Where is my order ORD1025?",
  "conversation_id": "demo_conversation_01"
}
```

### Expected Workflow

1. Detects the `ORDER_STATUS` intent.
2. Routes the request to the order lookup workflow.
3. Extracts the order ID.
4. Retrieves the simulated order details.
5. Generates a response using the available order information.
6. Maintains the conversation context for follow-up questions.

## Human Support Escalation

Customers can request assistance from a human support agent.

Example request:

```json
{
  "message": "I want to speak to a human support agent",
  "conversation_id": "demo_escalation_01"
}
```

The system:

1. Detects the `HUMAN_SUPPORT` intent.
2. Routes the request to human escalation.
3. Creates a support ticket.
4. Saves the ticket ID in conversation context.
5. Returns the ticket details and an escalation confirmation.

Repeated escalation requests within the same conversation reuse an existing open ticket for the same issue category.

## Run Automated Tests

Execute the complete test suite:

```bash
python -m pytest -v
```

**Latest verified test result:**

```text
52 passed
0 failed
```

The automated tests cover:

- Intent detection and routing
- Customer messaging API
- Order and payment services
- Cancellation and refund eligibility
- Delivery investigation and verification
- Policy retrieval
- Support ticket creation and management

## Current Limitations

- Order and payment records are simulated.
- Cancellation and refund operations are demonstrations, not real financial transactions.
- Conversation history and support tickets use in-memory storage and reset when the application restarts.
- The knowledge base contains locally defined support policies.
- No external e-commerce platform, payment gateway, or customer-support platform is connected.
- The project is a backend prototype and is not intended for production deployment without additional infrastructure, persistence, security, and monitoring.

## Future Improvements

- Persistent storage using PostgreSQL.
- Redis-based conversation and response caching.
- Integration with real e-commerce and payment APIs.
- Authentication and role-based access control for support agents.
- Integration with external customer support platforms.
- Improved observability, logging, and production deployment.

## Project Goal

The goal of this project is to demonstrate how intent detection, contextual conversation handling, semantic policy retrieval, business-rule-based workflows, and automated support ticket escalation can work together to reduce customer effort and improve customer support resolution.

**Repository:** https://github.com/Sejal282/ai-powered-conversational-support
