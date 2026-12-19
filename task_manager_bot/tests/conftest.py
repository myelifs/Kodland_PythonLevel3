import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import TaskDatabase  # noqa: E402


@pytest.fixture
def db(tmp_path):
    database = TaskDatabase(str(tmp_path / "test.db"))
    yield database
    database.close()
