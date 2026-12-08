
from sqlalchemy import text

from src.core.database import engine


def test_sqlalchemy_database_connection():
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_database()")
        )

        database_name = result.scalar_one()

    assert database_name == "nexora_db"


def test_sqlalchemy_uses_postgresql():
    assert engine.dialect.name == "postgresql"


def test_sqlalchemy_uses_psycopg():
    assert engine.dialect.driver == "psycopg"
