
import pytest

from app.services.embeddings.validator import EmbeddingValidator


def test_valid_embedding():
    assert EmbeddingValidator.validate_embedding(
        [0.1, 0.2, 0.3],
        expected_dimensions=3
    )


def test_empty_embedding_rejected():
    with pytest.raises(ValueError):
        EmbeddingValidator.validate_embedding([])


def test_wrong_dimensions_rejected():
    with pytest.raises(ValueError):
        EmbeddingValidator.validate_embedding(
            [0.1, 0.2],
            expected_dimensions=3
        )


def test_non_numeric_values_rejected():
    with pytest.raises(TypeError):
        EmbeddingValidator.validate_embedding([0.1, "invalid"])


def test_nan_rejected():
    with pytest.raises(ValueError):
        EmbeddingValidator.validate_embedding([0.1, float("nan")])


def test_infinity_rejected():
    with pytest.raises(ValueError):
        EmbeddingValidator.validate_embedding([0.1, float("inf")])


def test_valid_embedding_collection():
    embeddings = [
        [0.1, 0.2, 0.3],
        [0.4, 0.5, 0.6]
    ]

    assert EmbeddingValidator.validate_embeddings(embeddings)


def test_inconsistent_dimensions_rejected():
    embeddings = [
        [0.1, 0.2, 0.3],
        [0.4, 0.5]
    ]

    with pytest.raises(ValueError):
        EmbeddingValidator.validate_embeddings(embeddings)
