from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from pathlib import Path

app = FastAPI(title="qa-testbed")
templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))

_items = [
    {"id": 1, "text": "Wire up senior_qa"},
    {"id": 2, "text": "Wire up design_qa"},
    {"id": 3, "text": "Ship the orchestrator"},
]


class Item(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "items": _items})


@app.get("/api/items")
def get_items():
    return _items


@app.post("/api/items", status_code=201)
def add_item(item: Item):
    new = {"id": len(_items) + 1, "text": item.text}
    _items.append(new)
    return new


@app.get("/api/items/{item_id}")
def get_item(item_id: int):
    for item in _items:
        if item["id"] == item_id:
            return item
    return JSONResponse(status_code=404, content={"detail": "Item not found"})
