
from app.services.embeddings.base import EmbeddingProvider


class BatchEmbeddingProcessor:
    """
    Processes multiple texts into embeddings in configurable batches.
    """

    def __init__(
        self,
        provider: EmbeddingProvider,
        batch_size: int = 32
    ):
        if isinstance(batch_size, bool) or not isinstance(batch_size, int) or batch_size <= 0:
            raise ValueError("Batch size must be a positive integer.")

        self.provider = provider
        self.batch_size = batch_size

    def process(self, texts: list[str]) -> list[list[float]]:
        if not isinstance(texts, list):
            raise TypeError("Texts must be provided as a list.")

        if not texts:
            return []

        if any(not isinstance(text, str) or not text.strip() for text in texts):
            raise ValueError("Every text must be a non-empty string.")

        embeddings = []

        for start in range(0, len(texts), self.batch_size):
            batch = texts[start:start + self.batch_size]

            batch_embeddings = self.provider.embed_texts(batch)

            if len(batch_embeddings) != len(batch):
                raise ValueError(
                    "Provider returned an unexpected number of embeddings."
                )

            embeddings.extend(batch_embeddings)

        return embeddings
