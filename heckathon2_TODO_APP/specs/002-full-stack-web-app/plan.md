# Architectural Plan: Phase II Full-Stack Transition

## 1. Scope & Dependencies
- **In Scope**:
  - FastAPI backend service with UV.
  - Next.js 16+ frontend (App Router).
  - PostgreSQL schema via SQLModel (mapped to Neon).
  - Authentication via Better Auth integration.
- **Out of Scope**:
  - Social logins (OAuth2) - simplified to email/password for Phase II.
  - Task labels/categories (reserved for Phase III).
  - Real-time collaboration.

## 2. Key Decisions & Rationale

### 2.1 Backend Management: UV
- **Choice**: Use `uv` for package management and project isolation.
- **Rationale**: Extremely fast, reliable, and simplifies Python dependency management in complex projects.

### 2.2 ORM: SQLModel
- **Choice**: `sqlmodel` (wrapping SQLAlchemy and Pydantic).
- **Rationale**: Provides native type-safety across the database and API layers with minimal boilerplate.

### 2.3 Identity: Better Auth
- **Choice**: `better-auth`.
- **Rationale**: Modern authentication library that integrates well with Next.js and provides robust security defaults.

## 3. Interfaces & API Contracts

### 3.1 Task Schema
- `id`: UUID (Primary Key)
- `user_id`: UUID (Foreign Key to Auth User)
- `title`: String (Required)
- `description`: String (Optional)
- `is_completed`: Boolean (Default: False)
- `created_at`: Datetime
- `updated_at`: Datetime

### 3.2 REST Endpoints
- `GET /api/tasks`: List all tasks for current user.
- `POST /api/tasks`: Create new task.
- `GET /api/tasks/{id}`: Get task details.
- `PUT /api/tasks/{id}`: Update task.
- `DELETE /api/tasks/{id}`: Delete task.
- `PATCH /api/tasks/{id}/toggle`: Toggle completion status.

## 4. Data Management
- **Source of Truth**: Neon Serverless PostgreSQL.
- **Migration Strategy**: Use `alembic` (managed via SQLModel) for schema evolution.

## 5. Security & Risk
- **Risk**: Data leakage between users.
- **Mitigation**: Every database query MUST include a filter on `user_id` derived from the verified session token.
- **Risk**: SQL Injection.
- **Mitigation**: Mandatory use of SQLModel statement builders; no raw SQL strings.

## 6. Evaluation & Validation
- **DoD**: All CRUD operations verified in the browser. Database records confirm multi-user isolation.
