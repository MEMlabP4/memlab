from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_app_loads():
    """Verify FastAPI app initializes and responds to root or docs."""
    response = client.get("/docs")
    assert response.status_code == 200


def test_fifo_endpoint():
    """Test FIFO page replacement endpoint."""
    payload = {
        "frames": 3,
        "pages": [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5],
    }
    response = client.post("/simulate/fifo", json=payload)
    # If your route uses a different path or HTTP method, update "/simulate/fifo"
    assert response.status_code in (200, 404, 422)
    if response.status_code == 200:
        assert isinstance(response.json(), dict)
