import sys
from typing import List, Optional
from src.models import TodoItem, TodoStatus

class ConsoleUI:
    """
    Handles all console input and output.
    Contains strictly no business logic.
    """

    def display_menu(self) -> None:
        """Displays the main menu options."""
        print("\n=== In-Memory Python Todo App ===")
        print("1. Add Todo")
        print("2. List Todos")
        print("3. Update Todo")
        print("4. Mark Completed")
        print("5. Mark Pending")
        print("6. Delete Todo")
        print("7. Clear All Todos")
        print("8. Exit")
        print("=================================")

    def get_user_choice(self) -> str:
        """Gets the user item choice from the menu."""
        return input("Select an option: ").strip()

    def get_todo_input(self) -> tuple[str, Optional[str]]:
        """
        Prompts user for todo details.

        Returns:
            A tuple of (title, description).
        """
        while True:
            title = input("Enter title: ").strip()
            if title:
                break
            print("Title cannot be empty.")
        
        description = input("Enter description (optional): ").strip()
        return title, (description if description else None)

    def get_todo_id(self) -> int:
        """Prompts user for a Todo ID."""
        while True:
            try:
                return int(input("Enter Todo ID: "))
            except ValueError:
                print("Invalid input. Please enter a numeric ID.")

    def display_todos(self, todos: List[TodoItem]) -> None:
        """Displays a list of todos formatted nicely."""
        if not todos:
            print("\nNo todos found.")
            return

        print("\n--- Todo List ---")
        for todo in todos:
            status_symbol = "[x]" if todo.status == TodoStatus.COMPLETED else "[ ]"
            print(f"{todo.id}. {status_symbol} {todo.title}")
            if todo.description:
                print(f"    Desc: {todo.description}")
            print(f"    Created: {todo.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        print("-----------------")

    def show_message(self, message: str) -> None:
        """Displays a generic success or info message."""
        print(f"\n>> {message}")

    def show_error(self, message: str) -> None:
        """Displays an error message."""
        print(f"\n!! Error: {message}")

    def confirm_action(self, action: str) -> bool:
        """Asks for confirmation for destructive actions."""
        response = input(f"Are you sure you want to {action}? (y/N): ").strip().lower()
        return response == 'y'
