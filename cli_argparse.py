import argparse
from task_storage import load_tasks, add_task, complete_task
from printer import generate_pdf


def main():
    parser = argparse.ArgumentParser(description="Керування завданнями TaskHub")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="Показати завдання")
    add_parser = sub.add_parser("add", help="Додати завдання")
    add_parser.add_argument("title")
    add_parser.add_argument("--description", default="")
    done_parser = sub.add_parser("done", help="Позначити завдання виконаним")
    done_parser.add_argument("id", type=int)
    sub.add_parser("print", help="Створити PDF-звіт")

    args = parser.parse_args()
    if args.command == "list":
        for task in load_tasks():
            print(f"{task['id']}. {task['title']} — {task['status']}")
    elif args.command == "add":
        task = add_task(args.title, args.description)
        print(f"Додано завдання №{task['id']}.")
    elif args.command == "done":
        print("Статус змінено." if complete_task(args.id) else "Завдання не знайдено.")
    elif args.command == "print":
        print(f"Звіт створено: {generate_pdf()}")


if __name__ == "__main__":
    main()
