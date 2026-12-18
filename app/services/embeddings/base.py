
from abc import ABC, abstractmethod


class EmbeddingProvider(ABC):
    """
    Base interface for all embedding providers used by Nexora.
    """

    @abstractmethod
    def embed_text(self, text: str) -> list[float]:
        """
        Convert a single text into an embedding vector.
        """
        raise NotImplementedError

    @abstractmethod
    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        """
        Convert multiple texts into embedding vectors.
        """
        raise NotImplementedError
