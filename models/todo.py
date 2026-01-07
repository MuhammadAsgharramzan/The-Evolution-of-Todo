from pydantic import BaseModel, field_validator
from typing import Optional


class TodoBase(BaseModel):
    """Base model for Todo with validation rules"""
    title: str

    @field_validator('title')
    def validate_title(cls, v):
        if not v or not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()


class TodoCreate(TodoBase):
    """Model for creating a new todo - title required, completed defaults to False"""
    pass  # completed will default to False in the service layer


class TodoUpdate(BaseModel):
    """Model for updating a todo - all fields optional for partial updates"""
    title: Optional[str] = None
    completed: Optional[bool] = None

    @field_validator('title')
    def validate_title(cls, v):
        if v is not None and (not v or not v.strip()):
            raise ValueError('Title cannot be empty')
        return v.strip() if v else v

    @field_validator('completed')
    def validate_completed(cls, v):
        if v is not None and not isinstance(v, bool):
            raise ValueError('Completed field must be a boolean')
        return v


class Todo(TodoBase):
    """Complete Todo model with id and completed status"""
    id: int
    completed: bool = False

    @field_validator('completed')
    def validate_completed(cls, v):
        if not isinstance(v, bool):
            raise ValueError('Completed field must be a boolean')
        return v