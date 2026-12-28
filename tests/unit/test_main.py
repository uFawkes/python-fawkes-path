"""Unit tests for python-fawkes-path FastAPI service."""

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.mark.unit
def test_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Hello from the python-fawkes-path!"
    assert data["version"] == "0.1.9"


@pytest.mark.unit
def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


@pytest.mark.unit
def test_ready():
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json()["status"] == "ready"


@pytest.mark.unit
def test_info():
    response = client.get("/info")
    assert response.status_code == 200
    data = response.json()
    assert data["service"] == "python-fawkes-path"
    assert data["version"] == "0.1.9"


@pytest.mark.unit
def test_metrics_endpoint():
    response = client.get("/metrics")
    assert response.status_code == 200
    assert b"http_requests_total" in response.content


@pytest.mark.unit
def test_demo_span():
    response = client.get("/demo/span")
    assert response.status_code == 200
    data = response.json()
    assert "trace_id" in data
    assert len(data["trace_id"]) == 32  # 128-bit hex


@pytest.mark.unit
def test_metric_labels_do_not_grow_with_what_clients_send():
    client.get("/no-such-page-1")
    client.get("/no-such-page-2")
    client.request("MADEUP", "/")
    body = client.get("/metrics").text
    assert "no-such-page" not in body
    assert "MADEUP" not in body
    assert 'endpoint="unmatched"' in body
    assert 'method="OTHER"' in body
