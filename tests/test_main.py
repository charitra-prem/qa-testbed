from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"ok": True}


def test_index_renders():
    r = client.get("/")
    assert r.status_code == 200
    assert "counter" in r.text.lower()


def test_get_items():
    r = client.get("/api/items")
    assert r.status_code == 200
    assert len(r.json()) == 3


def test_post_item():
    r = client.post("/api/items", json={"text": "fourth"})
    assert r.status_code == 201
    r2 = client.get("/api/items")
    assert len(r2.json()) == 4


def test_get_item_by_id():
    r = client.get("/api/items/1")
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == 1
    assert "text" in data


def test_get_item_not_found():
    r = client.get("/api/items/9999")
    assert r.status_code == 404
    assert r.json()["detail"] == "Item not found"
