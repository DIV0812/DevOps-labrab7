import os

os.environ.setdefault("DB_ADDR", "localhost")
os.environ.setdefault("DB_USER", "test")
os.environ.setdefault("DB_PASSWORD", "test")
os.environ.setdefault("DB_NAME", "test")
os.environ.setdefault("DATABASE_URL", "sqlite://")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from user_backend.__main__ import app
from user_backend.db.session import engine
from user_backend.models.base import Base
from user_backend.models.user import User


@pytest.fixture()
def client():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with Session(engine) as db:
        db.add_all(
            [
                User(id=1, name="Ivan Ivanov", age=20, male=True),
                User(id=2, name="Petr Petrov", age=21, male=True),
            ]
        )
        db.commit()

    with TestClient(app) as test_client:
        yield test_client
