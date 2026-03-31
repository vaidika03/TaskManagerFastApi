
# TaskManagerFastApi
Create a FastAPI-based backend to manage tasks with full CRUD, filtering, sorting, and pagination. Later, we’ll add GenAI/RAG features for natural language queries and summaries.

1️⃣ Milestone 1 – Project Setup

What we did:

Initialized FastAPI project
Set up APIRouter for modular endpoints
Configured SQLAlchemy + SQLite/PostgreSQL database connection
Defined Task model (ORM)

FastAPI Concepts Covered:

APIRouter
Dependency Injection (DB session)
Basic GET endpoint

Folder Structure Example:

project/
│
├─ app/
│   ├─ main.py           # FastAPI app instance
│   ├─ routers/
│   │   └─ tasks.py      # Task endpoints
│   ├─ models/
│   │   └─ task.py       # SQLAlchemy Task model
│   ├─ schemas/
│   │   └─ task.py       # Pydantic models for request/response
│   └─ core/
│       └─ database.py   # DB session & engine
2️⃣ Milestone 2 – Basic CRUD

What we did:

Implemented POST endpoint → Create tasks
Implemented GET endpoint → Retrieve tasks
Added optional query parameters for filtering
Introduced HTTPException for errors

FastAPI Concepts Covered:

Path and Query parameters
Request body validation with Pydantic
JSON responses and exception handling
3️⃣ Milestone 3 – Update & Delete

What we did:

Implemented PUT endpoint → Update task description/status
Implemented DELETE endpoint → Delete a task by ID
Combined dynamic GET endpoint → fetch tasks by ID, status, or both

FastAPI Concepts Covered:

PUT & DELETE methods
Dynamic filtering using SQLAlchemy
Optional query parameters
Database commit, refresh, and delete operations

Sample GET Endpoint Logic:

/tasks/?id=2&status=pending → fetch task with ID=2 and status=pending
Single endpoint handles multiple filters
4️⃣ Milestone 4 – Advanced Features

What we did:

Added sorting (asc/desc) based on any column
Added pagination using skip and limit
Added search by task description
Refined dynamic filtering for multiple query parameters
Improved error handling

FastAPI Concepts Covered:

Dynamic query building with SQLAlchemy
Optional query params with defaults and descriptions
Pagination: skip + limit
Sorting: asc/desc
Return multiple tasks as JSON

Example Usage:

GET /tasks/?status=pending&sort_by=id&order=asc&skip=0&limit=5
Returns first 5 pending tasks, sorted by ID ascending