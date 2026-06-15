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


def test_body_font_bumped():
    r = client.get("/")
    assert "18px" in r.text


def test_counter_button_after_list():
    r = client.get("/")
    ul_pos = r.text.index('<ul class="todos">')
    btn_pos = r.text.index('id="counter"')
    assert btn_pos > ul_pos, "counter button should appear after the todo list"


def test_get_items():
    r = client.get("/api/items")
    assert r.status_code == 200
    assert len(r.json()) == 3


def test_post_item():
    r = client.post("/api/items", json={"text": "fourth"})
    assert r.status_code == 201
    r2 = client.get("/api/items")
    assert len(r2.json()) == 4
