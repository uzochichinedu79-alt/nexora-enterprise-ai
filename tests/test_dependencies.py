
from src.api.dependencies import get_settings


def test_get_settings_returns_settings():
    config = get_settings()

    assert config.APP_NAME == "Nexora"
    assert config.ENVIRONMENT == "development"


def test_get_settings_uses_cached_instance():
    first_instance = get_settings()
    second_instance = get_settings()

    assert first_instance is second_instance
