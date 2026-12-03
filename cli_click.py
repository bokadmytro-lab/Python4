import click
from task_storage import load_tasks, add_task, complete_task
from printer import generate_pdf


@click.group()
def cli():
    """Команди для роботи з TaskHub."""


@cli.command("list")
def list_tasks():
    for task in load_tasks():
        click.echo(f"{task['id']}. {task['title']} — {task['status']}")


@cli.command("add")
@click.argument("title")
@click.option("--description", default="", help="Опис завдання")
def add(title, description):
    task = add_task(title, description)
    click.echo(f"Додано завдання №{task['id']}.")


@cli.command("done")
@click.argument("task_id", type=int)
def done(task_id):
    click.echo("Статус змінено." if complete_task(task_id) else "Завдання не знайдено.")


@cli.command("print")
def print_report():
    click.echo(f"Звіт створено: {generate_pdf()}")


if __name__ == "__main__":
    cli()
