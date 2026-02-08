# src/services.py
from src.models import TodoItem
from typing import List, Optional

class TodoService:
    def __init__(self):
        self.todos: List[TodoItem] = []
        self.counter = 1

    def create_todo(self, title: str, description: Optional[str] = None) -> TodoItem:
        todo = TodoItem(id=self.counter, title=title, description=description)
        self.todos.append(todo)
        self.counter += 1
        return todo

    def list_todos(self) -> List[TodoItem]:
        return self.todos

    def get_todo(self, todo_id: int) -> Optional[TodoItem]:
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None

    def update_todo(self, todo_id: int, title: Optional[str] = None, description: Optional[str] = None):
        todo = self.get_todo(todo_id)
        if todo:
            if title is not None:
                todo.title = title
            if description is not None:
                todo.description = description
            return todo
        return None

    def mark_completed(self, todo_id: int) -> bool:
        todo = self.get_todo(todo_id)
        if todo:
            todo.completed = True
            return True
        return False

    def mark_pending(self, todo_id: int) -> bool:
        todo = self.get_todo(todo_id)
        if todo:
            todo.completed = False
            return True
        return False

    def delete_todo(self, todo_id: int) -> bool:
        todo = self.get_todo(todo_id)
        if todo:
            self.todos.remove(todo)
            return True
        return False

    def clear_all(self):
        self.todos.clear()
