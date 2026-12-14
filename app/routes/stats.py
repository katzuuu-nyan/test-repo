from fastapi import APIRouter
from app import store

router = APIRouter(tags=["statistics"])


@router.get("/stats")
def get_stats():
    tasks = store.all_tasks()
    by_status = {"pending": 0, "in_progress": 0, "completed": 0}
    by_priority = {"low": 0, "medium": 0, "high": 0}
    for task in tasks:
        by_status[task.status] += 1
        by_priority[task.priority] += 1
    return {
        "total": len(tasks),
        "by_status": by_status,
        "by_priority": by_priority,
    }
