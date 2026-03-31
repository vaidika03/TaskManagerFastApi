from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from schemas.task import Task as TaskSchema,TaskUpdate
from sqlalchemy import asc, desc
from models.task import Task
from core.database import get_db

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.get("/")
def get_tasks(
    id: int = Query(None, description="Fetch task by ID"),
    status: str = Query(None, description="Filter tasks by status"),
    search: str = Query(None, description="Search in description"),
    sort_by: str = Query("id", description="Field to sort by"),
    order: str = Query("asc", description="Sort order: asc or desc"),
    skip: int = Query(0, ge=0, description="Number of tasks to skip"),
    limit: int = Query(10, ge=1, description="Number of tasks to return"),
    db: Session = Depends(get_db)
):
    query = db.query(Task)

    ## If ID provided, fetch single task
    if id is not None:
        task = query.filter(Task.id == id).first()
        if not task:
            raise HTTPException(status_code=404, detail=f"Task with {id} not found")
        return {"message":"Task fetched", "task": task}

    #Apply filters
    if status is not None:
        query = query.filter(Task.status == status)
    if search is not None:
        query = query.filter(Task.description.ilike(f"%{search}%"))

    #Sorting
    sort_columns = getattr(Task,sort_by,None)
    if not sort_columns:
        raise HTTPException(status_code=400, detail=f"Cannot sort by '{sort_by}'")
    query = query.order_by(asc(sort_columns) if order == "asc" else desc(sort_columns))
    
    #pagination
    tasks = query.offset(skip).limit(limit).all()
      
    if not tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message":"Task fetched", "task": tasks}

"""
@router.get("/")
def get_tasks(
    id: int = Query(None,description="Filter by task ID"), 
    status: str = Query(None,description="Filter by status e.g. pending/done"), 
    db: Session = Depends(get_db)
):
    query = db.query(Task)

    #dynamically fetching rows
    if id is not None:
        query = query.filter(Task.id == id)
    if status is not None:
        query = query.filter(Task.status == status)

    tasks = query.all()
      
    if not tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message":"Task fetched", "task": tasks}
"""

@router.post("/")
def create_tasks(task: TaskSchema, db : Session = Depends(get_db)):
    db_task = Task(**task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return {"message":"Task Created", "task":db_task}


@router.delete("/{task_id}")
def delete_task(task_id:int, db:Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return {"message":"task deleted", "task": task}


@router.put("/{task_id}")
def update_task(task_id:int,task_update : TaskUpdate , db:Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    if task_update.status is not None:
        task.status = task_update.status

    if task_update.description is not None:
        task.description = task_update.description

    db.commit()
    db.refresh(task)
    return {"message":"Task updated", "task":task}

