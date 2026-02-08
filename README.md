# In-Memory Python Todo Application (Phase I)

This is a clean, modular, console-based Todo application written in Python. It manages todos entirely in memory without any persistent storage or database.

## Features
- **Create** new todos with title and optional description.
- **List** all todos showing status and creation time.
- **Update** existing todos.
- **Mark** todos as Completed or Pending.
- **Delete** individual todos.
- **Clear** all todos (resets memory).
- **In-Memory Store**: Data is lost when the application exits.

## Architecture
The project follows a clean architecture with strict separation of concerns:
- `src/models.py`: Data structures (`TodoItem`, `TodoStatus`).
- `src/services.py`: Business logic and state management (`TodoService`).
- `src/ui.py`: CLI interaction (`ConsoleUI`).
- `src/main.py`: Application entry point.

## Prerequisites
- Python 3.9+
- `uv` (optional, for dependency management) or `pip`.

## How to Run

### Using Python directly
```bash
python src/main.py
```

### Using uv
```bash
uv run src/main.py
```

## Running Tests
To verify the business logic, you can run the included unit tests:

```bash
uv run pytest
```
OR
```bash
pytest
```

## How Memory Works
The application uses a `TodoService` class which holds a dictionary `_todos` in RAM.
- `_todos: Dict[int, TodoItem]` maps IDs to Todo objects.
- `_id_counter` maintains the auto-incrementing ID.
- The `clear_all` method resets this dictionary and counter.
- All state survives as long as the python process is running.
- Exiting the app releases the memory.

## Future Plans (Phase II)
This Phase I implementation is designed to be extensible. To add persistence (File I/O or Database), one would:
1. Create a Repository interface.
2. Implement the interface for File/DB storage.
3. Inject the repository into `TodoService` instead of using the raw dictionary.
