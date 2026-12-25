from langchain_huggingface import HuggingFaceEmbeddings


def get_embeddings():
    # Runs locally; the model is downloaded on first use.
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
