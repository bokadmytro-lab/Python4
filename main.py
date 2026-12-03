from task_storage import load_tasks, add_task, complete_task, delete_task
from printer import generate_pdf


def show_tasks():
    tasks = load_tasks()
    if not tasks:
        print("Список завдань порожній.")
        return
    for task in tasks:
        print(f"{task['id']}. {task['title']} — {task['status']}")


def run():
    print("TaskHub. Команди: list, add, done, delete, print, exit")
    while True:
        command = input("\nВведіть команду: ").strip().lower()

        if command == "list":
            show_tasks()
        elif command == "add":
            title = input("Назва завдання: ").strip()
            if title:
                description = input("Опис (можна пропустити): ").strip()
                task = add_task(title, description)
                print(f"Додано завдання №{task['id']}.")
            else:
                print("Назва не може бути порожньою.")
        elif command == "done":
            try:
                task_id = int(input("Номер завдання: "))
                print("Статус змінено." if complete_task(task_id) else "Завдання не знайдено.")
            except ValueError:
                print("Потрібно ввести ціле число.")
        elif command == "delete":
            try:
                task_id = int(input("Номер завдання: "))
                print("Завдання видалено." if delete_task(task_id) else "Завдання не знайдено.")
            except ValueError:
                print("Потрібно ввести ціле число.")
        elif command == "print":
            try:
                path = generate_pdf()
                print(f"PDF-звіт створено: {path}")
            except Exception as error:
                print(f"Помилка створення PDF: {error}")
        elif command == "exit":
            print("Роботу завершено.")
            break
        else:
            print("Невідома команда.")


if __name__ == "__main__":
    run()
