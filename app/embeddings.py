
from functools import lru_cache

from langchain_community.embeddings.fastembed import FastEmbedEmbeddings


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def get_embeddings() -> FastEmbedEmbeddings:
    """
    Return a shared FastEmbed ONNX embedding model.
    The model is loaded only once per application process.
    """

    return FastEmbedEmbeddings(
        model_name=MODEL_NAME,
        max_length=256,
        batch_size=16,
        threads=2,
    )
