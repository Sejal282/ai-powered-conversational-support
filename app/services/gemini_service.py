
import os

from dotenv import load_dotenv
from google import genai


load_dotenv()


def get_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing. Check your .env file."
        )

    return genai.Client(api_key=api_key)


def generate_gemini_response(prompt: str) -> str:
    """Generate a general response using Gemini."""

    model_name = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.8-flash"
    )

    client = get_gemini_client()

    response = client.models.generate_content(
        model=model_name,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text.strip()


def generate_policy_response(
    question: str,
    relevant_policies: list
) -> str:
    """
    Generate a customer support answer grounded
    in policies retrieved by the semantic search system.
    """

    if not relevant_policies:
        return (
            "I couldn't find a relevant support policy. "
            "Please contact our support team for assistance."
        )

    policy_context = "\n\n".join(
        [
            (
                f"Policy category: {policy['category']}\n"
                f"Policy content: {policy['content']}"
            )
            for policy in relevant_policies
        ]
    )

    prompt = f"""
You are a helpful customer support assistant.

Answer the customer's question using ONLY the
support policy information provided below.

Rules:
1. Do not invent policies, deadlines, fees, or conditions.
2. Do not use outside knowledge to add policy details.
3. If the policies do not contain enough information,
   clearly say that you cannot confirm the answer.
4. Explain the answer in simple, polite language.
5. Keep the answer concise and easy to understand.
6. Do not claim that an action has been completed.
7. Do not make cancellation, refund, payment, or
   order-status decisions.

Retrieved support policies:
{policy_context}

Customer question:
{question}

Write the customer-facing answer:
"""

    return generate_gemini_response(prompt)
