from fastapi import FastAPI
from app.routes.issues import router as issues_router
from app.middleware.timer import issue_middleware
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.middleware('http')(issue_middleware)

app.add_middleware(
    CORSMiddleware, 
    allow_origins=["*"],  # Adjust this to your frontend's origin in production
    allow_credentials=True,
    allow_methods=["POST"],
    allow_headers=["*"]
    )

app.include_router(issues_router)
@app.get("/health")
def health():
    return {"status": "ok", "message": "Server is running"}

# items = [
#     {"id": 1, "name": "Issue 1", "status": "open"},
#     {"id": 2, "name": "Issue 2", "status": "closed"},
#     {"id": 3, "name": "Issue 3", "status": "in progress"},
# ]

# @app.get("/health")
# def health():
#     return {"status": "ok"}

# @app.get("/items")
# def read_items():
#     return {"items": items}

# @app.get("/item/{item_id}")
# def read_item(item_id: int):
#     for item in items:
#         if item["id"] == item_id:
#             return item
#     return  "Error: Item not found"

# @app.post("/item")
# def create_item(item: dict):
#     items.append(item)
#     return items