from todo_logic import add_priority


def test_priority_1():
    assert add_priority("Учёба", 1) == "Учёба (!!!)"


def test_priority_2():
    assert add_priority("Работа", 2) == "Работа (!!)"


def test_priority_3():
    assert add_priority("Дом", 3) == "Дом (!)"


def test_invalid_priority():
    assert add_priority("Задача", 5) == "Задача"
