from todo_logic import create_task

tasks = []


def add_task(name, priority):
    task = create_task(name, priority)
    tasks.append(task)
    return task


def get_tasks():
    return tasks


def clear_tasks():
    tasks.clear()
