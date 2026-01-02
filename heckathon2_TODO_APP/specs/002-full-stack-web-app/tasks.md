# Implementation Tasks: Phase II Full-Stack Web App

## Phase II.1: Backend Foundation (API & Data)

- [ ] **Task 2.1.1**: Initialize Backend Project
  - Run `uv init backend`
  - Add dependencies: `fastapi`, `uvicorn`, `sqlmodel`, `psycopg2-binary`, `python-dotenv`
  - Setup `.env` for Neon connection string.
- [ ] **Task 2.1.2**: Define Data Models
  - Create `models.py` with SQLModel for `Task` and `User`.
  - Implement sequential ID or UUID depending on Neon best practices.
- [ ] **Task 2.1.3**: Implement CRUD Logic
  - Create FastAPI routes for all 5 core features.
  - Ensure `user_id` filtering is present on all queries.
- [ ] **Task 2.1.4**: Integration with Better Auth
  - Research and implement session verification middleware in FastAPI.

## Phase II.2: Frontend Development (UI & UX)

- [ ] **Task 2.2.1**: Initialize Next.js App
  - Create `frontend/` using `npx create-next-app@latest`.
  - Configure Tailwind CSS for responsive design.
- [ ] **Task 2.2.2**: Setup Better Auth Frontend
  - Implement login/signup pages.
  - Setup authentication state management.
- [ ] **Task 2.2.3**: Build Task Dashboard
  - List view with status indicators.
  - Forms for adding and updating tasks.
  - Confirmation modals for deletion.
- [ ] **Task 2.2.4**: API Consumption
  - Use Fetch API or TanStack Query to integrate with the FastAPI backend.

## Phase II.3: Validation & Deployment

- [ ] **Task 2.3.1**: End-to-End Testing
  - Verify full workflow: Register -> Login -> Add -> Update -> Complete -> Delete -> Logout.
- [ ] **Task 2.3.2**: Multi-User Verification
  - Login as two different users in incognito/separate browsers.
  - Verify no data visibility between accounts.
