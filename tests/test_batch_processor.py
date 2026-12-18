
import pytest

from app.services.embeddings.base import EmbeddingProvider
from app.services.embeddings.batch_processor import BatchEmbeddingProcessor


class DummyEmbeddingProvider(EmbeddingProvider):

    def embed_text(self, text: str) -> list[float]:
        return [float(len(text))]

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        return [[float(len(text))] for text in texts]


def test_process_multiple_texts():
    provider = DummyEmbeddingProvider()
    processor = BatchEmbeddingProcessor(provider, batch_size=2)

    texts = ["first", "second", "third"]

    result = processor.process(texts)

    assert len(result) == 3
    assert result[0] == [5.0]
    assert result[1] == [6.0]
    assert result[2] == [5.0]


def test_empty_input_returns_empty_list():
    processor = BatchEmbeddingProcessor(DummyEmbeddingProvider())

    assert processor.process([]) == []


def test_invalid_batch_size():
    with pytest.raises(ValueError):
        BatchEmbeddingProcessor(DummyEmbeddingProvider(), batch_size=0)


def test_invalid_text_rejected():
    processor = BatchEmbeddingProcessor(DummyEmbeddingProvider())

    with pytest.raises(ValueError):
        processor.process(["valid text", ""])


def test_provider_result_count_is_validated():
    class BrokenProvider(DummyEmbeddingProvider):

        def embed_texts(self, texts: list[str]) -> list[list[float]]:
            return []

    processor = BatchEmbeddingProcessor(BrokenProvider(), batch_size=2)

    with pytest.raises(ValueError):
        processor.process(["first", "second"])
