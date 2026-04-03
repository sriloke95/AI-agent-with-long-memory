from sentence_transformers import SentenceTransformer
from src.utils.logger import setup_logger
import numpy as np

logger = setup_logger(__name__)

class EmbeddingGenerator:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.logger = logger
    
    def embed_documents(self, documents: list[str]) -> np.ndarray:
        """Generate embeddings for documents"""
        embeddings = self.model.encode(documents)
        self.logger.info(f"Generated embeddings for {len(documents)} documents")
        return embeddings
    
    def embed_query(self, query: str) -> np.ndarray:
        """Generate embedding for single query"""
        embedding = self.model.encode([query])
        return embedding[0]
