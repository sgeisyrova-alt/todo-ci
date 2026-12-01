from todo_api import add_task, get_tasks


def main():
    name = input("Введите задачу: ")
    priority = int(input("Введите приоритет (1-3): "))

    add_task(name, priority)

    print("Список задач:")
    for task in get_tasks():
        print(task["title"])


if __name__ == "__main__":
    main()
