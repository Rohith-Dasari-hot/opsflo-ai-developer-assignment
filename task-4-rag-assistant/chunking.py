from langchain_text_splitters import RecursiveCharacterTextSplitter


def split(documents):
    # Documents are short: 400 characters keeps about one topic per chunk.
    return RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=60).split_documents(documents)
