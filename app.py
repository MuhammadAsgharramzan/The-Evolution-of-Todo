from fastapi import FastAPI, HTTPException, Body
from typing import List
from models.todo import Todo, TodoCreate, TodoUpdate
from storage.in_memory_store import todo_store
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

app = FastAPI(title="Todo API", description="A simple todo application API", version="1.0.0")


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    """Convert 422 validation errors to 400 errors with detail message"""
    return JSONResponse(
        status_code=400,
        content={"detail": "Validation error in request body"}
    )


@app.post("/todos", response_model=Todo, status_code=201)
def create_todo(todo_create: TodoCreate = Body(...)):
    """Create a new todo item with auto-incremented ID and default completion status"""
    try:
        return todo_store.create_todo(title=todo_create.title)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/todos", response_model=List[Todo])
def get_all_todos():
    """Retrieve all todo items"""
    return todo_store.get_all_todos()


@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    """Retrieve a specific todo item by ID"""
    todo = todo_store.get_todo_by_id(todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo_update: TodoUpdate = Body(...)):
    """Update a specific todo item with partial update semantics"""
    # Get the current todo to check if it exists
    current_todo = todo_store.get_todo_by_id(todo_id)
    if current_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")

    # Prepare update parameters, only update fields that were provided
    update_data = todo_update.model_dump(exclude_unset=True)

    # Validate the update data
    try:
        updated_todo = todo_store.update_todo(
            todo_id=todo_id,
            title=update_data.get('title'),
            completed=update_data.get('completed')
        )
        if updated_todo is None:
            raise HTTPException(status_code=404, detail="Todo not found")
        return updated_todo
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int):
    """Delete a specific todo item by ID"""
    success = todo_store.delete_todo(todo_id)
    if not success:
        raise HTTPException(status_code=404, detail="Todo not found")
    return