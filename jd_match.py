JD_KEYWORDS = {
    "retrieval": 15,
    "ranking": 15,
    "recommendation": 15,
    "search": 15,
    "embedding": 12,
    "embeddings": 12,
    "vector database": 12,
    "faiss": 12,
    "pinecone": 12,
    "milvus": 12,
    "weaviate": 12,
    "qdrant": 12,
    "ndcg": 10,
    "mrr": 10,
    "map": 10,
    "ab testing": 10,
    "python": 5,
}


def jd_match_score(candidate):

    text = str(candidate).lower()

    score = 0

    for keyword, weight in JD_KEYWORDS.items():
        if keyword in text:
            score += weight

    return min(score, 100)
