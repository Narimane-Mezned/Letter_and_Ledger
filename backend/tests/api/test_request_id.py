from fastapi.testclient import TestClient

from letterledger.main import create_app


def test_response_has_a_generated_request_id() -> None:
    client = TestClient(create_app())
    response = client.get("/health/live")
    assert len(response.headers["X-Request-ID"]) == 36


def test_valid_incoming_request_id_is_kept() -> None:
    client = TestClient(create_app())
    response = client.get("/health/live", headers={"X-Request-ID": "abc-12345678"})
    assert response.headers["X-Request-ID"] == "abc-12345678"


def test_invalid_incoming_request_id_is_replaced() -> None:
    client = TestClient(create_app())
    response = client.get("/health/live", headers={"X-Request-ID": "<script>"})
    assert response.headers["X-Request-ID"] != "<script>"
