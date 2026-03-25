from sqlalchemy.orm import Session
from . import models

def create_task(db: Session, task):
    db_task = models.TaskDB(**task.dict())
    db.add(db_task)
    db.commit() 
    db.refresh(db_task)
    return db_task


def get_tasks(db: Session):
    return db.query(models.TaskDB).all()


def get_task(db: Session, task_id: int):
    return db.query(models.TaskDB).filter(models.TaskDB.id == task_id).first()


def update_task(db: Session, task_id: int, updated_data):
    task = get_task(db, task_id)
    if task:
        for key, value in updated_data.dict().items():
            setattr(task, key, value)
        db.commit()
        db.refresh(task)
    return task


def delete_task(db: Session, task_id: int):
    task = get_task(db, task_id)
    if task:
        db.delete(task)
        db.commit()
    return task