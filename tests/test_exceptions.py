
import pytest

from fastapi import FastAPI
from fastapi.testclient import TestClient

from src.core.exceptions import (
    InvalidOperationError,
    NexoraException,
    ResourceConflictError,
    ResourceNotFoundError,
)
from src.core.exception_handlers import register_exception_handlers


@pytest.fixture
def test_app():
    app = FastAPI()
    register_exception_handlers(app)

    @app.get("/test/not-found")
    def not_found():
        raise ResourceNotFoundError()

    @app.get("/test/conflict")
    def conflict():
        raise ResourceConflictError()

    @app.get("/test/invalid")
    def invalid():
        raise InvalidOperationError()

    @app.get("/test/unexpected")
    def unexpected():
        raise RuntimeError("Sensitive internal database information")

    return app


@pytest.fixture
def client(test_app):
    return TestClient(
        test_app,
        raise_server_exceptions=False,
    )


def test_resource_not_found_returns_404(client):
    response = client.get("/test/not-found")

    assert response.status_code == 404
    assert response.json() == {
        "error": {
            "code": "RESOURCE_NOT_FOUND",
            "message": "The requested resource was not found.",
        }
    }


def test_resource_conflict_returns_409(client):
    response = client.get("/test/conflict")

    assert response.status_code == 409
    assert response.json()["error"]["code"] == "RESOURCE_CONFLICT"


def test_invalid_operation_returns_400(client):
    response = client.get("/test/invalid")

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "INVALID_OPERATION"


def test_unexpected_error_returns_generic_500(client):
    response = client.get("/test/unexpected")

    assert response.status_code == 500
    assert response.json() == {
        "error": {
            "code": "INTERNAL_ERROR",
            "message": "An unexpected error occurred.",
        }
    }

    assert "Sensitive internal database information" not in response.text


def test_custom_exception_inherits_from_base_exception():
    error = ResourceNotFoundError()

    assert isinstance(error, NexoraException)
    assert error.status_code == 404
