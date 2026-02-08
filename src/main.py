# src/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from src.services import TodoService
from src.models import TodoItem
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()
service = TodoService()

# CORS fix for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for testing
    allow_methods=["*"],
    allow_headers=["*"],
)

class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None

# Routes
@app.get("/todos", response_model=List[TodoItem])
def get_todos():
    return service.list_todos()

@app.post("/todos", response_model=TodoItem)
def create_todo(todo: TodoCreate):
    return service.create_todo(todo.title, todo.description)

@app.get("/todos/{todo_id}", response_model=TodoItem)
def get_todo(todo_id: int):
    todo = service.get_todo(todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@app.put("/todos/{todo_id}", response_model=TodoItem)
def update_todo(todo_id: int, todo: TodoUpdate):
    updated = service.update_todo(todo_id, todo.title, todo.description)
    if not updated:
        raise HTTPException(status_code=404, detail="Todo not found")
    return updated

@app.patch("/todos/{todo_id}/complete")
def mark_complete(todo_id: int):
    if not service.mark_completed(todo_id):
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Marked as completed"}

@app.patch("/todos/{todo_id}/pending")
def mark_pending(todo_id: int):
    if not service.mark_pending(todo_id):
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Marked as pending"}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    if not service.delete_todo(todo_id):
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Deleted successfully"}

@app.delete("/todos")
def clear_all():
    service.clear_all()
    return {"message": "All todos cleared"}
