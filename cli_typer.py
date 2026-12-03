import typer
from task_storage import load_tasks, add_task, complete_task
from printer import generate_pdf

app = typer.Typer(help="Керування завданнями TaskHub")


@app.command("list")
def list_tasks():
    for task in load_tasks():
        typer.echo(f"{task['id']}. {task['title']} — {task['status']}")


@app.command("add")
def add(title: str, description: str = ""):
    task = add_task(title, description)
    typer.echo(f"Додано завдання №{task['id']}.")


@app.command("done")
def done(task_id: int):
    typer.echo("Статус змінено." if complete_task(task_id) else "Завдання не знайдено.")


@app.command("print")
def print_report():
    typer.echo(f"Звіт створено: {generate_pdf()}")


if __name__ == "__main__":
    app()
