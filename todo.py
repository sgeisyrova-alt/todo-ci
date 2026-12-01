from todo_logic import add_priority


def main():
    task = input("Введите задачу: ")
    priority = int(input("Введите приоритет (1-3): "))
    print(add_priority(task, priority))


if __name__ == "__main__":
    main()
