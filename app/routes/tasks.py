from fastapi import APIRouter, HTTPException, Query, Response, status
from app import store
from app.models import Task, TaskCreate, TaskUpdate, TaskStatus, TaskPriority

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate):
    return store.create_task(payload.title, payload.description, payload.priority)


@router.get("", response_model=list[Task])
def list_tasks(
    status_filter: TaskStatus | None = Query(default=None, alias="status"),
    priority: TaskPriority | None = None,
    q: str | None = Query(default=None, min_length=1, max_length=100),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
):
    tasks = store.all_tasks()
    if status_filter:
        tasks = [task for task in tasks if task.status == status_filter]
    if priority:
        tasks = [task for task in tasks if task.priority == priority]
    if q:
        term = q.casefold()
        tasks = [
            task for task in tasks
            if term in task.title.casefold() or term in task.description.casefold()
        ]
    return tasks[skip : skip + limit]


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int):
    task = store.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.patch("/{task_id}", response_model=Task)
def update_task(task_id: int, payload: TaskUpdate):
    task = store.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    changes = payload.model_dump(exclude_unset=True)
    updated = task.model_copy(update=changes)
    return store.save_task(updated)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_task(task_id: int):
    if not store.delete_task(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/{task_id}/complete", response_model=Task)
def complete_task(task_id: int):
    task = store.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    updated = task.model_copy(update={"status": "completed"})
    return store.save_task(updated)
