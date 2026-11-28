"""Configuration commune des tests (fournie).

- rend les modules du projet importables depuis tests/ ;
- fournit la fixture `connexion` : une base SQLite EN MÉMOIRE, recréée pour chaque test.
  Vos tests ne touchent donc jamais techstock.db.
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

import database  # noqa: E402


@pytest.fixture
def connexion():
    cx = database.get_connexion(":memory:")
    database.initialiser_base(cx)
    yield cx
    cx.close()
