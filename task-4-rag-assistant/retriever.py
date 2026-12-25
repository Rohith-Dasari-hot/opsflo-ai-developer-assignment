def retrieve(store, question, k=3):
    """Returns the closest chunks. Distance: lower means more similar."""
    return [
        {"source": doc.metadata["source"], "text": doc.page_content, "distance": round(float(score), 4)}
        for doc, score in store.similarity_search_with_score(question, k=k)
    ]
