# tests/conftest.py
import os
import sys
from pathlib import Path

# ensure workspace root is on sys.path so 'app' package can be imported
root = Path(__file__).parent.parent.resolve()
sys.path.insert(0, str(root))

import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    return TestClient(app)
