
import pytest

from pydantic import ValidationError

from src.core.config import Settings


def test_default_settings():
    config = Settings(_env_file=None)

    assert config.APP_NAME == "Nexora"
    assert config.ENVIRONMENT == "development"
    assert config.DEBUG is True


def test_development_environment():
    config = Settings(
        _env_file=None,
        ENVIRONMENT="development",
        DEBUG=True,
    )

    assert config.is_development is True
    assert config.is_production is False


def test_production_environment():
    config = Settings(
        _env_file=None,
        ENVIRONMENT="production",
        DEBUG=False,
    )

    assert config.is_production is True
    assert config.is_development is False


def test_environment_is_case_insensitive():
    config = Settings(
        _env_file=None,
        ENVIRONMENT="PRODUCTION",
        DEBUG=False,
    )

    assert config.ENVIRONMENT == "production"


def test_production_rejects_debug_mode():
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            ENVIRONMENT="production",
            DEBUG=True,
        )


def test_invalid_environment_is_rejected():
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            ENVIRONMENT="staging",
        )
