import os

import requests

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")


def test_health():
    response = requests.get(f"{BASE_URL}/health", timeout=5)
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_bug():
    response = requests.post(f"{BASE_URL}/bugs", json={"title": "Test bug"}, timeout=5)
    assert response.status_code == 201
    assert response.json()["title"] == "Test bug"