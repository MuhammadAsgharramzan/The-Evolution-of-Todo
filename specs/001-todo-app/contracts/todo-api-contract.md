# Todo API Contract

## Base URL
```
http://localhost:8000
```

## Endpoints

### Create Todo
```
POST /todos
```

#### Request
- **Content-Type**: `application/json`
- **Body**:
```json
{
  "title": "string (required, non-empty after trimming)"
}
```

#### Responses
- **201 Created**
```json
{
  "id": 1,
  "title": "string",
  "completed": false
}
```

- **400 Bad Request**
```json
{
  "detail": "Title cannot be empty"
}
```

### Get All Todos
```
GET /todos
```

#### Responses
- **200 OK**
```json
[
  {
    "id": 1,
    "title": "string",
    "completed": false
  },
  {
    "id": 2,
    "title": "string",
    "completed": true
  }
]
```

### Get Todo by ID
```
GET /todos/{id}
```

#### Parameters
- **id**: integer (path parameter)

#### Responses
- **200 OK**
```json
{
  "id": 1,
  "title": "string",
  "completed": false
}
```

- **404 Not Found**
```json
{
  "detail": "Todo not found"
}
```

### Update Todo
```
PUT /todos/{id}
```

#### Parameters
- **id**: integer (path parameter)

#### Request
- **Content-Type**: `application/json`
- **Body** (all fields optional for partial update):
```json
{
  "title": "string (optional)",
  "completed": true (optional)
}
```

#### Responses
- **200 OK**
```json
{
  "id": 1,
  "title": "string",
  "completed": true
}
```

- **400 Bad Request**
```json
{
  "detail": "Completed field must be a boolean"
}
```

- **404 Not Found**
```json
{
  "detail": "Todo not found"
}
```

### Delete Todo
```
DELETE /todos/{id}
```

#### Parameters
- **id**: integer (path parameter)

#### Responses
- **204 No Content**

- **404 Not Found**
```json
{
  "detail": "Todo not found"
}
```