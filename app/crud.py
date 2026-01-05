from typing import List, Optional
from sqlalchemy.orm import Session
from app.models import Task

def get_tasks(db: Session) -> List[Task]:
    return db.query(Task).all()

def create_task(db: Session, title: str) -> Task:
    task = Task(title=title)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def complete_task(db: Session, task_id: int) -> Optional[Task]:
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        return None

    task.completed = True
    db.commit()
    return task
