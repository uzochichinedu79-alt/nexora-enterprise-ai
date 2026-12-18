
import math
from numbers import Real


class EmbeddingValidator:
    """
    Validates individual embeddings and collections of embeddings.
    """

    @staticmethod
    def validate_embedding(
        embedding: list[float],
        expected_dimensions: int | None = None
    ) -> bool:

        if not isinstance(embedding, (list, tuple)):
            raise TypeError("Embedding must be a list or tuple.")

        if not embedding:
            raise ValueError("Embedding cannot be empty.")

        if expected_dimensions is not None:
            if (
                isinstance(expected_dimensions, bool)
                or not isinstance(expected_dimensions, int)
                or expected_dimensions <= 0
            ):
                raise ValueError(
                    "Expected dimensions must be a positive integer."
                )

            if len(embedding) != expected_dimensions:
                raise ValueError(
                    f"Expected {expected_dimensions} dimensions, "
                    f"received {len(embedding)}."
                )

        for value in embedding:
            if isinstance(value, bool) or not isinstance(value, Real):
                raise TypeError("Embedding values must be numeric.")

            if not math.isfinite(value):
                raise ValueError(
                    "Embedding contains NaN or infinite values."
                )

        return True

    @classmethod
    def validate_embeddings(
        cls,
        embeddings: list[list[float]],
        expected_dimensions: int | None = None
    ) -> bool:

        if not isinstance(embeddings, list):
            raise TypeError("Embeddings must be provided as a list.")

        if not embeddings:
            raise ValueError("Embeddings collection cannot be empty.")

        dimensions = expected_dimensions

        for embedding in embeddings:
            cls.validate_embedding(
                embedding,
                expected_dimensions=dimensions
            )

            if dimensions is None:
                dimensions = len(embedding)

        return True

