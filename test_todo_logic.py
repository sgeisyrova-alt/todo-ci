from todo_logic import add_priority, create_task
from todo_api import add_task, get_tasks, clear_tasks


def test_priority_1():
    assert add_priority("Учёба", 1) == "Учёба (!!!)"


def test_priority_2():
    assert add_priority("Работа", 2) == "Работа (!!)"


def test_priority_3():
    assert add_priority("Дом", 3) == "Дом (!)"


def test_invalid_priority():
    assert add_priority("Задача", 5) == "Задача"


def test_create_task():
    task = create_task("Учёба", 1)
    assert task["priority"] == 1


def test_add_task():
    clear_tasks()
    add_task("Тест", 2)
    assert len(get_tasks()) == 1
    clear_tasks()
