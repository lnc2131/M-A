import os
from dataclasses import dataclass


@dataclass
class Settings:
    use_mock_providers: bool = os.getenv("USE_MOCK_PROVIDERS", "true").lower() == "true"
    use_mock_embeddings: bool = os.getenv("USE_MOCK_EMBEDDINGS", "true").lower() == "true"
    vector_store: str = os.getenv("VECTOR_STORE", "milvus")  # milvus or mock
    milvus_uri: str = os.getenv("MILVUS_URI", "localhost:19530")
    milvus_collection: str = os.getenv("MILVUS_COLLECTION", "kb_chunks")
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

    perplexity_api_key: str | None = os.getenv("PERPLEXITY_API_KEY")
    serper_api_key: str | None = os.getenv("SERPER_API_KEY")
    openai_api_key: str | None = os.getenv("OPENAI_API_KEY")


settings = Settings()
