# Quickstart Guide: Todo Application (Phase 1)

## Prerequisites
- Python 3.11+
- pip package manager

## Setup Instructions

1. **Install Dependencies**
```bash
pip install fastapi uvicorn python-multipart
```

2. **Create Project Structure**
```bash
mkdir todo-app
cd todo-app
touch app.py
mkdir models services storage
touch models/__init__.py services/__init__.py storage/__init__.py
```

3. **Run the Application**
```bash
uvicorn app:app --reload
```

The application will be available at `http://localhost:8000`

## Available Endpoints

- `GET /todos` - Get all todos
- `GET /todos/{id}` - Get a specific todo
- `POST /todos` - Create a new todo
- `PUT /todos/{id}` - Update a todo (partial updates supported)
- `DELETE /todos/{id}` - Delete a todo

## Example Usage

Create a todo:
```bash
curl -X POST http://localhost:8000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn FastAPI"}'
```

Get all todos:
```bash
curl http://localhost:8000/todos
```

Update a todo:
```bash
curl -X PUT http://localhost:8000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```