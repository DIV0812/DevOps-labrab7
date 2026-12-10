from typing import Optional

from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
import sqlalchemy.exc
from sqlalchemy.orm import sessionmaker, Session

from user_backend.settings import settings

def _create_engine():
    if settings.DATABASE_URL:
        kwargs = {}
        if settings.DATABASE_URL.startswith("sqlite"):
            kwargs["connect_args"] = {"check_same_thread": False}
            if ":memory:" in settings.DATABASE_URL or settings.DATABASE_URL.rstrip("/") == "sqlite:":
                kwargs["poolclass"] = StaticPool
        return create_engine(settings.DATABASE_URL, **kwargs)

    return create_engine(
        "{}://{}:{}@{}:{}/{}".format(
            "postgresql+psycopg2",
            settings.DB_USER,
            settings.DB_PASSWORD,
            settings.DB_ADDR,
            settings.DB_PORT,
            settings.DB_NAME
        )
    )

engine = _create_engine()

_session = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Database:
    def __init__(self, url: Optional[str] = None):
        if url is None:
            self._engine = engine
            self._maker = _session
        else:
            self._engine = create_engine(url)
            self._maker = sessionmaker(autocommit=False, autoflush=False, bind=self._engine)

    def __enter__(self) -> Session:
        try:
            self._session = self._maker()
            return self._session
        except sqlalchemy.exc.TimeoutError:
            raise TimeoutError("can't connect to database")

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self._session.rollback()
        else:
            self._session.commit()
        self._session.close()
        self._session = None
        return False
