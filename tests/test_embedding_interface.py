
import pytest

from app.services.embeddings.base import EmbeddingProvider


class IncompleteEmbeddingProvider(EmbeddingProvider):
    pass


class DummyEmbeddingProvider(EmbeddingProvider):

    def embed_text(self, text: str) -> list[float]:
        return [0.1, 0.2, 0.3]

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        return [
            [0.1, 0.2, 0.3]
            for _ in texts
        ]


def test_incomplete_provider_cannot_be_instantiated():
    with pytest.raises(TypeError):
        IncompleteEmbeddingProvider()


def test_single_text_embedding():
    provider = DummyEmbeddingProvider()

    result = provider.embed_text("Nexora is an AI assistant")

    assert result == [0.1, 0.2, 0.3]


def test_batch_text_embeddings():
    provider = DummyEmbeddingProvider()

    result = provider.embed_texts([
        "First document",
        "Second document"
    ])

    assert len(result) == 2
    assert all(len(vector) == 3 for vector in result)
