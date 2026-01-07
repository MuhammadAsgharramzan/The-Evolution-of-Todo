# The Evolution of Todo

A minimal FastAPI-based todo application built using the Spec-Driven Development (SDD) methodology. This project demonstrates a complete todo app with clean CRUD API, in-memory storage, and full SDD workflow implementation.

## 🚀 Features

- **FastAPI Backend**: Modern, fast (high-performance) web framework for building APIs with Python
- **CRUD Operations**: Full Create, Read, Update, Delete functionality for todo items
- **In-Memory Storage**: Lightweight storage solution for development and demonstration
- **Clean API Design**: Well-structured endpoints with proper HTTP status codes
- **SDD Workflow**: Complete implementation following Spec-Driven Development methodology

## 📋 API Endpoints

- `POST /todos` - Create a new todo item
- `GET /todos` - Retrieve all todo items
- `GET /todos/{todo_id}` - Retrieve a specific todo item
- `PUT /todos/{todo_id}` - Update a specific todo item
- `DELETE /todos/{todo_id}` - Delete a specific todo item

## 🛠️ Tech Stack

- **Framework**: FastAPI
- **Runtime**: Python 3.14+
- **API Documentation**: Automatic interactive API docs
- **Data Validation**: Pydantic models
- **Development Methodology**: Spec-Driven Development (SDD)

## 📦 Requirements

- Python 3.14+
- FastAPI
- uvicorn
- Pydantic

## 🔧 Installation & Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/MuhammadAsgharramzan/The-Evolution-of-Todo.git
   cd The-Evolution-of-Todo
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   uvicorn app:app --reload
   ```

4. Visit `http://127.0.0.1:8000` to access the application
5. Visit `http://127.0.0.1:8000/docs` for interactive API documentation

## 📚 Usage

### Creating a Todo
```bash
POST /todos
{
  "title": "Complete the project"
}
```

### Getting All Todos
```bash
GET /todos
```

### Getting a Specific Todo
```bash
GET /todos/{id}
```

### Updating a Todo
```bash
PUT /todos/{id}
{
  "title": "Updated todo title",
  "completed": true
}
```

### Deleting a Todo
```bash
DELETE /todos/{id}
```

## 🏗️ Project Structure

- `app.py` - Main FastAPI application with all endpoints
- `models/todo.py` - Pydantic models for todo items
- `storage/in_memory_store.py` - In-memory storage implementation
- `specs/` - Complete SDD workflow artifacts
- `history/prompts/` - Prompt History Records (PHRs)

## 📈 SDD Workflow

This project was built following the complete Spec-Driven Development (SDD) workflow:

1. **Constitution** - Project principles and quality standards
2. **Specify** - Feature specifications and requirements
3. **Clarify** - Requirement clarifications and validations
4. **Plan** - Architecture and technical approach
5. **Tasks** - Implementation breakdown with test cases
6. **Implement** - Code implementation and testing

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit pull requests for improvements.

## 📄 License

This project is open source and available under the MIT License.