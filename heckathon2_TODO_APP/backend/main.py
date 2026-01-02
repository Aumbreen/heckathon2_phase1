from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
import uuid

from .database import get_session, init_db
from .models import Task, TaskCreate, TaskUpdate

app = FastAPI(title="TODO App API")

@app.on_event("startup")
def on_startup():
    # Note: In production, use Alembic for migrations
    # init_db()
    pass

@app.get("/api/health")
def health_check():
    return {"status": "ok"}

# Task endpoints (placeholder for real auth, currently uses query param user_id)

@app.get("/api/tasks", response_model=List[Task])
def list_tasks(user_id: uuid.UUID, session: Session = Depends(get_session)):
    statement = select(Task).where(Task.user_id == user_id)
    return session.exec(statement).all()

@app.post("/api/tasks", response_model=Task)
def create_task(task_in: TaskCreate, user_id: uuid.UUID, session: Session = Depends(get_session)):
    db_task = Task.model_validate(task_in, update={"user_id": user_id})
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@app.get("/api/tasks/{task_id}", response_model=Task)
def get_task(task_id: uuid.UUID, user_id: uuid.UUID, session: Session = Depends(get_session)):
    task = session.get(Task, task_id)
    if not task or task.user_id != user_id:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.put("/api/tasks/{task_id}", response_model=Task)
def update_task(task_id: uuid.UUID, task_in: TaskUpdate, user_id: uuid.UUID, session: Session = Depends(get_session)):
    db_task = session.get(Task, task_id)
    if not db_task or db_task.user_id != user_id:
        raise HTTPException(status_code=404, detail="Task not found")

    task_data = task_in.model_dump(exclude_unset=True)
    for key, value in task_data.items():
        setattr(db_task, key, value)

    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@app.delete("/api/tasks/{task_id}")
def delete_task(task_id: uuid.UUID, user_id: uuid.UUID, session: Session = Depends(get_session)):
    db_task = session.get(Task, task_id)
    if not db_task or db_task.user_id != user_id:
        raise HTTPException(status_code=404, detail="Task not found")

    session.delete(db_task)
    session.commit()
    return {"ok": True}

@app.patch("/api/tasks/{task_id}/toggle", response_model=Task)
def toggle_task(task_id: uuid.UUID, user_id: uuid.UUID, session: Session = Depends(get_session)):
    db_task = session.get(Task, task_id)
    if not db_task or db_task.user_id != user_id:
        raise HTTPException(status_code=404, detail="Task not found")

    db_task.is_completed = not db_task.is_completed
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task
