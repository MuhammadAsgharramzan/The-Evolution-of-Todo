from typing import Dict, List, Optional
from models.todo import Todo
from fastapi import HTTPException


class InMemoryTodoStore:
    """In-memory storage for todos with auto-increment ID generation"""

    def __init__(self):
        self._todos: Dict[int, Todo] = {}
        self._next_id = 1

    def _generate_id(self) -> int:
        """Generate the next available ID"""
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def create_todo(self, title: str) -> Todo:
        """Create a new todo with auto-incremented ID and default completion status"""
        new_id = self._generate_id()
        todo = Todo(
            id=new_id,
            title=title,
            completed=False
        )
        self._todos[new_id] = todo
        return todo

    def get_all_todos(self) -> List[Todo]:
        """Retrieve all todos"""
        return list(self._todos.values())

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """Retrieve a specific todo by ID"""
        return self._todos.get(todo_id)

    def update_todo(self, todo_id: int, title: Optional[str] = None, completed: Optional[bool] = None) -> Optional[Todo]:
        """Update an existing todo with partial update semantics"""
        if todo_id not in self._todos:
            return None

        todo = self._todos[todo_id]

        # Update fields only if provided (partial update semantics)
        if title is not None:
            todo.title = title
        if completed is not None:
            todo.completed = completed

        self._todos[todo_id] = todo
        return todo

    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo by ID"""
        if todo_id not in self._todos:
            return False

        del self._todos[todo_id]
        return True


# Global instance of the storage
todo_store = InMemoryTodoStore()