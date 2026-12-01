from todo_logic import add_priority

tasks = []


def create_task(name, priority):
    task = add_priority(name, priority)
    tasks.append(task)
    return task


def get_tasks():
    return tasks
