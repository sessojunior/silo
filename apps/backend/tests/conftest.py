from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest
import sqlalchemy
from sqlalchemy.engine import Engine

_sqlite_engines: list[Engine] = []
_original_create_engine: Callable[..., Engine] = sqlalchemy.create_engine


def _tracked_create_engine(*args: Any, **kwargs: Any) -> Engine:
    engine = _original_create_engine(*args, **kwargs)
    database_url = kwargs.get("url", args[0] if args else "")
    if str(database_url).startswith("sqlite"):
        _sqlite_engines.append(engine)
    return engine


sqlalchemy.create_engine = _tracked_create_engine


@pytest.fixture(autouse=True)
def dispose_test_sqlite_engines() -> None:
    yield
    while _sqlite_engines:
        _sqlite_engines.pop().dispose()
