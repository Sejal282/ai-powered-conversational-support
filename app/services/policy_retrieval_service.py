
import numpy as np
from fastembed import TextEmbedding

from app.knowledge_base.policies import SUPPORT_POLICIES


_model = None
_policy_embeddings = None


def get_embedding_model():
    global _model

    if _model is None:
        _model = TextEmbedding(
            model_name="BAAI/bge-small-en-v1.5"
        )

    return _model


def get_policy_embeddings():
    global _policy_embeddings

    if _policy_embeddings is None:
        model = get_embedding_model()

        policy_texts = [
            policy["content"]
            for policy in SUPPORT_POLICIES
        ]

        _policy_embeddings = np.array(
            list(model.passage_embed(policy_texts))
        )

    return _policy_embeddings


def retrieve_relevant_policies(
    query: str,
    top_k: int = 2
):
    model = get_embedding_model()

    query_embedding = np.array(
        list(model.query_embed(query))
    )[0]

    policy_embeddings = get_policy_embeddings()

    similarities = np.dot(
        policy_embeddings,
        query_embedding
    ) / (
        np.linalg.norm(policy_embeddings, axis=1)
        * np.linalg.norm(query_embedding)
    )

    ranked_indices = np.argsort(similarities)[::-1]

    results = []

    for index in ranked_indices[:top_k]:
        policy = SUPPORT_POLICIES[index]

        results.append({
            "policy_id": policy["policy_id"],
            "category": policy["category"],
            "content": policy["content"],
            "relevance_score": round(
                float(similarities[index]),
                4
            )
        })

    return results
