# Data Model: Todo Application (Phase 1)

## Todo Entity

### Fields
- **id**: Integer (Auto-incremented, starting from 1)
  - Primary identifier
  - Generated automatically
  - Unique across all todos

- **title**: String (Non-empty after trimming)
  - Required field
  - Must not be empty after whitespace trimming
  - Validation: Reject if empty or whitespace-only

- **completed**: Boolean
  - Required field
  - Must be a valid boolean value
  - Validation: Reject non-boolean values

### Validation Rules
1. **Title Validation**:
   - Must be a string
   - After trimming whitespace, length must be > 0
   - Return 400 Bad Request if validation fails

2. **Completed Validation**:
   - Must be a boolean value (true/false)
   - Return 400 Bad Request if non-boolean value provided

3. **ID Generation**:
   - Auto-incremented integers starting from 1
   - Generated upon creation
   - Unique across all todos

### State Transitions
- **Creation**: id=auto-generated, title=user-provided, completed=false (default)
- **Update**: Any field can be modified based on partial update semantics
- **Deletion**: Entry removed from storage

## Todo Collection

### Structure
- In-memory storage using Python dictionary
- Key: todo id (integer)
- Value: todo object with id, title, completed fields

### Operations
- **Create**: Add new todo with auto-generated id
- **Read**: Retrieve single todo by id or all todos
- **Update**: Modify existing todo fields (partial updates allowed)
- **Delete**: Remove todo by id