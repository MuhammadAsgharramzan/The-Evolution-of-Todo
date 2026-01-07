---
description: "Task list for Todo Application (Phase 1) implementation"
---

# Tasks: Todo Application (Phase 1)

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: Project root with models/, services/, storage/ directories
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project root directory structure
- [x] T002 Create requirements.txt with FastAPI, uvicorn, pydantic dependencies
- [x] T003 [P] Create models/ directory with __init__.py
- [x] T004 [P] Create services/ directory with __init__.py
- [x] T005 [P] Create storage/ directory with __init__.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create todo data model in models/todo.py with id, title, completed fields
- [x] T007 Create todo schemas in models/todo.py with validation rules (title non-empty, completed boolean)
- [x] T008 Implement in-memory storage in storage/in_memory_store.py with auto-increment ID generator
- [x] T009 Implement basic CRUD operations in storage/in_memory_store.py (create, read all, read by id, update, delete)
- [x] T010 Create FastAPI app in app.py with proper error handling
- [x] T011 Configure error responses to follow FastAPI default format with detail field

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create Todo Items (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new todo items through a REST API with validation

**Independent Test**: Can make a POST request to /todos with a valid title and verify the todo is created with a unique ID and default completion status of false

### Implementation for User Story 1

- [x] T012 [US1] Create POST /todos endpoint in app.py that accepts todo creation requests
- [x] T013 [US1] Implement validation for empty/whitespace-only titles in todo creation
- [x] T014 [US1] Implement storage.create_todo() function to add new todos with auto-incremented IDs
- [x] T015 [US1] Return 201 Created with todo object when creation is successful
- [x] T016 [US1] Return 400 Bad Request with detail message when title validation fails

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Retrieve Todo Items (Priority: P1)

**Goal**: Enable users to retrieve all todo items or a specific todo item through a REST API

**Independent Test**: Can create a todo and then make GET requests to /todos (for all) and /todos/{id} (for specific) to verify data retrieval

### Implementation for User Story 2

- [x] T017 [US2] Create GET /todos endpoint in app.py that returns all todos
- [x] T018 [US2] Create GET /todos/{id} endpoint in app.py that returns a specific todo
- [x] T019 [US2] Implement storage.get_all_todos() function to retrieve all todos
- [x] T020 [US2] Implement storage.get_todo_by_id() function to retrieve a specific todo
- [x] T021 [US2] Return 404 Not Found with detail message when todo ID doesn't exist

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Todo Items (Priority: P2)

**Goal**: Enable users to update todo items through a REST API to mark tasks as completed or change their titles

**Independent Test**: Can create a todo, update it with a PUT request, and verify the changes were applied with partial update semantics

### Implementation for User Story 3

- [x] T022 [US3] Create PUT /todos/{id} endpoint in app.py that supports partial updates
- [x] T023 [US3] Implement validation for completed field to ensure it's a boolean
- [x] T024 [US3] Implement storage.update_todo() function with partial update semantics
- [x] T025 [US3] Return 404 Not Found when trying to update a non-existent todo
- [x] T026 [US3] Return 400 Bad Request when completed field is not a boolean

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Todo Items (Priority: P2)

**Goal**: Enable users to delete todo items through a REST API to remove completed or unwanted tasks

**Independent Test**: Can create a todo, delete it with a DELETE request, and verify it no longer exists

### Implementation for User Story 4

- [x] T027 [US4] Create DELETE /todos/{id} endpoint in app.py
- [x] T028 [US4] Implement storage.delete_todo() function to remove todos by ID
- [x] T029 [US4] Return 204 No Content when deletion is successful
- [x] T030 [US4] Return 404 Not Found when trying to delete a non-existent todo

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T031 Add comprehensive error handling for malformed JSON requests
- [x] T032 Add input validation for all API endpoints
- [x] T033 [P] Add API documentation with Swagger/OpenAPI
- [x] T034 Add proper HTTP status codes for all operations (200, 201, 204, 400, 404)
- [x] T035 Run validation against quickstart.md scenarios

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all components for User Story 1:
Task: "Create POST /todos endpoint in app.py that accepts todo creation requests"
Task: "Implement validation for empty/whitespace-only titles in todo creation"
Task: "Implement storage.create_todo() function to add new todos with auto-incremented IDs"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence