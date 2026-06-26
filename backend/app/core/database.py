"""ChromaDB vector database setup."""

import chromadb
from chromadb.config import Settings as ChromaSettings
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)

_client: chromadb.Client = None
_collection = None


async def init_db():
    """Initialize ChromaDB client and collection."""
    global _client, _collection
    
    logger.info("🗄️  Initializing ChromaDB...")
    
    _client = chromadb.PersistentClient(
        path=settings.CHROMA_DIR,
        settings=ChromaSettings(anonymized_telemetry=False)
    )
    
    # Get or create the images collection
    _collection = _client.get_or_create_collection(
        name=settings.COLLECTION_NAME,
        metadata={
            "hnsw:space": "cosine",
            "description": "Image embeddings for similarity search"
        }
    )
    
    count = _collection.count()
    logger.info(f"✅ ChromaDB ready — {count} images indexed")


def get_collection():
    """Return the active ChromaDB collection."""
    if _collection is None:
        raise RuntimeError("Database not initialized. Call init_db() first.")
    return _collection


def get_client():
    """Return the ChromaDB client."""
    if _client is None:
        raise RuntimeError("Database not initialized. Call init_db() first.")
    return _client
