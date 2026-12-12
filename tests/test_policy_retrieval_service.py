
from app.services.policy_retrieval_service import retrieve_relevant_policies


def test_return_policy_retrieval():
    results = retrieve_relevant_policies(
        "How many days do I have to return a product?"
    )

    assert results[0]["category"] == "Return Policy"


def test_refund_policy_retrieval():
    results = retrieve_relevant_policies(
        "How long does a refund take?"
    )

    assert results[0]["category"] == "Refund Policy"


def test_cancellation_policy_retrieval():
    results = retrieve_relevant_policies(
        "Can I cancel an order after it has shipped?"
    )

    assert results[0]["category"] == "Cancellation Policy"


def test_delivery_policy_retrieval():
    results = retrieve_relevant_policies(
        "My package says delivered but I cannot find it."
    )

    assert results[0]["category"] == "Delivery Policy"


def test_duplicate_payment_policy_retrieval():
    results = retrieve_relevant_policies(
        "I was charged twice for my order."
    )

    assert results[0]["category"] == "Payment Policy"


def test_failed_payment_policy_retrieval():
    results = retrieve_relevant_policies(
        "My payment failed but money was deducted."
    )

    assert results[0]["category"] == "Payment Policy"


def test_retrieval_returns_relevance_scores():
    results = retrieve_relevant_policies(
        "How can I return my order?"
    )

    assert len(results) == 2
    assert all("relevance_score" in result for result in results)
    assert all(isinstance(result["relevance_score"], float) for result in results)
