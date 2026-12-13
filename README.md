# AI-Powered Conversational Support & Resolution Engine

An intelligent e-commerce customer support backend built with Python and FastAPI. The system understands customer requests, maintains conversation context, investigates order and payment issues, retrieves relevant support policies using semantic search, and generates policy-grounded responses with Google Gemini.

It also supports simulated cancellation and refund workflows, delivery investigations, and human-agent escalation through a support ticket management system.

**Core Philosophy: Minimum Customer Effort, Maximum Resolution.**

## Key Features

- **Multi-Intent Detection:** Identifies customer requests involving order status, cancellation, refunds, returns, payments, delivery issues, and human support.
- **Intent-Based Routing:** Directs customer requests to the appropriate business workflow.
- **Context-Aware Conversations:** Maintains conversation history and remembers details such as order IDs and pending actions across messages.
- **Order Management:** Retrieves simulated order information and delivery status.
- **Cancellation Workflow:** Checks cancellation eligibility and requests customer confirmation before processing a simulated cancellation.
- **Refund Workflow:** Checks refund eligibility and simulates refund processing.
- **Payment Investigation:** Handles duplicate payment complaints and failed payments where money was deducted.
- **Delivery Investigation:** Investigates missing deliveries and supports delivery verification and resolution.
- **Semantic Policy Retrieval:** Uses FastEmbed embeddings and cosine similarity to retrieve relevant support policies from a local knowledge base.
- **Gemini-Powered Responses:** Uses retrieved policy content as context for Google Gemini to generate concise, policy-grounded customer responses.
- **Fallback Handling:** Provides a policy-based fallback response when Gemini generation fails.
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
| FastEmbed | Text embeddings for semantic retrieval |
| NumPy | Cosine similarity calculations |
| Google Gemini API | LLM-based policy response generation |
| google-genai | Gemini API integration |
| python-dotenv | Environment variable management |
| Pytest | Automated testing |
| HTTPX | API testing |

## RAG Architecture

The policy question-answering workflow combines semantic retrieval with LLM-based response generation.

1. **Customer Query:** The customer submits a support-policy question.
2. **Intent Detection:** The system identifies the relevant policy-related intent.
3. **Semantic Retrieval:** FastEmbed generates text embeddings, and NumPy cosine similarity identifies relevant policies from the local knowledge base.
4. **Context Preparation:** The retrieved policy content is added to a structured prompt.
5. **LLM Generation:** Google Gemini generates a concise response using the retrieved policy information.
6. **Fallback Handling:** If Gemini is unavailable or generation fails, the system returns a policy-based fallback response.

The prompt instructs Gemini to use only the retrieved policies, avoid inventing conditions or deadlines, and acknowledge when the available information is insufficient.

**Architecture note:** Policy retrieval uses local embeddings and NumPy similarity calculations. The current implementation does not use a separate vector database.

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
│   │   ├── gemini_service.py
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
│   ├── test_gemini_service.py
│   ├── test_intent_service.py
│   ├── test_message_api.py
│   ├── test_order_payment_services.py
│   ├── test_policy_retrieval_service.py
│   └── test_ticket_service.py
│
├── .env.example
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

## Gemini API Configuration

The project uses the Google Gemini API for policy-grounded response generation.

### 1. Get a Gemini API key

Create an API key through [Google AI Studio](https://aistudio.google.com/apikey).

### 2. Create your environment file

Copy the example configuration:

```bash
cp .env.example .env
```

### 3. Configure your API key

Open `.env` and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.8-flash
```

Replace the placeholder with your own API key.

**Security:** Never commit your actual `.env` file or expose your API key publicly. The `.env` file is excluded through `.gitignore`.

Gemini API availability and usage depend on the model and account quota. If generation fails, the application uses its policy-based fallback.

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

### Order Tracking

**POST `/messages`**

Request:

```json
{
  "message": "Where is my order ORD1025?",
  "conversation_id": "demo_conversation_01"
}
```

Expected workflow:

1. Detects the `ORDER_STATUS` intent.
2. Routes the request to the order lookup workflow.
3. Extracts the order ID.
4. Retrieves simulated order details.
5. Generates a response using the available order information.
6. Maintains conversation context for follow-up questions.

### Policy Question Answering

**POST `/messages`**

Request:

```json
{
  "message": "How long does a refund take?",
  "conversation_id": "demo_policy_01"
}
```

Expected workflow:

1. Detects the `REFUND_POLICY` intent.
2. Routes the request to `KNOWLEDGE_RETRIEVAL`.
3. Retrieves relevant refund policies using semantic similarity.
4. Supplies the retrieved policy content to Gemini.
5. Returns a customer-facing answer grounded in the retrieved information.

If Gemini generation is unavailable, the system returns the retrieved policy content through its fallback mechanism.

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
5. Returns the ticket details and escalation confirmation.

Repeated escalation requests within the same conversation reuse an existing open ticket for the same issue category.

## Run Automated Tests

Execute the complete test suite:

```bash
python -m pytest -v
```

**Latest verified test result:**

```text
57 passed
0 failed
```

The automated tests cover:

- Intent detection and routing
- Customer messaging API
- Order and payment services
- Cancellation and refund eligibility
- Delivery investigation and verification
- Semantic policy retrieval
- Gemini response generation using mocked API responses
- Gemini failure and fallback handling
- Support ticket creation and management

Gemini unit tests use mocked responses to verify application behavior without depending on live API availability or consuming API quota.

## Current Limitations

- Order and payment records are simulated.
- Cancellation and refund operations are demonstrations, not real financial transactions.
- Conversation history and support tickets use in-memory storage and reset when the application restarts.
- The knowledge base contains locally defined support policies.
- Semantic retrieval uses embeddings and NumPy similarity calculations rather than a dedicated vector database.
- Gemini response generation requires a configured API key and available API quota.
- No external e-commerce platform, payment gateway, or customer-support platform is connected.
- The project is a backend prototype and requires additional infrastructure, persistence, security, and monitoring before production deployment.

## Future Improvements

- Persistent storage using PostgreSQL.
- Dedicated vector database for scalable policy retrieval.
- Redis-based conversation and response caching.
- Integration with real e-commerce and payment APIs.
- Authentication and role-based access control for support agents.
- Integration with external customer support platforms.
- Improved observability, logging, and production deployment.

## Project Goal

The goal of this project is to demonstrate how intent detection, contextual conversation handling, semantic policy retrieval, LLM-powered response generation, business-rule-based workflows, and automated support ticket escalation can work together to reduce customer effort and improve customer support resolution.

**Repository:** https://github.com/Sejal282/ai-powered-conversational-support
