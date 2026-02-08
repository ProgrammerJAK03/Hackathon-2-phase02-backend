import pytest
from src.services import TodoService
from src.models import TodoStatus

@pytest.fixture
def service():
    """Fixture to provide a clean service instance for each test."""
    return TodoService()

def test_create_todo(service):
    todo = service.create_todo("Buy milk", "2% fat")
    assert todo.id == 1
    assert todo.title == "Buy milk"
    assert todo.description == "2% fat"
    assert todo.status == TodoStatus.PENDING

def test_list_todos(service):
    service.create_todo("One")
    service.create_todo("Two")
    todos = service.list_todos()
    assert len(todos) == 2
    assert todos[0].title == "One"
    assert todos[1].title == "Two"

def test_get_todo(service):
    todo_created = service.create_todo("Test")
    todo_fetched = service.get_todo(todo_created.id)
    assert todo_fetched == todo_created
    assert service.get_todo(999) is None

def test_update_todo(service):
    todo = service.create_todo("Old Title")
    service.update_todo(todo.id, title="New Title")
    assert todo.title == "New Title"
    
    service.update_todo(todo.id, description="New Desc")
    assert todo.description == "New Desc"

def test_mark_completed_pending(service):
    todo = service.create_todo("Task")
    service.mark_completed(todo.id)
    assert todo.status == TodoStatus.COMPLETED
    
    service.mark_pending(todo.id)
    assert todo.status == TodoStatus.PENDING

def test_delete_todo(service):
    todo = service.create_todo("Delete me")
    assert service.delete_todo(todo.id) is True
    assert service.get_todo(todo.id) is None
    assert service.delete_todo(999) is False

def test_clear_all(service):
    service.create_todo("A")
    service.create_todo("B")
    service.clear_all()
    assert len(service.list_todos()) == 0
    
    # Verify ID counter reset
    todo = service.create_todo("New First")
    assert todo.id == 1
