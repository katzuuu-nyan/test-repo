from app.models import Task

_tasks: dict[int, Task] = {}
_next_id = 1


def all_tasks() -> list[Task]:
    return list(_tasks.values())


def get_task(task_id: int) -> Task | None:
    return _tasks.get(task_id)


def create_task(title: str, description: str, priority: str) -> Task:
    global _next_id
    task = Task(
        id=_next_id,
        title=title,
        description=description,
        priority=priority,
        status="pending",
    )
    _tasks[_next_id] = task
    _next_id += 1
    return task


def save_task(task: Task) -> Task:
    _tasks[task.id] = task
    return task


def delete_task(task_id: int) -> bool:
    return _tasks.pop(task_id, None) is not None


def reset_store() -> None:
    global _next_id
    _tasks.clear()
    _next_id = 1
