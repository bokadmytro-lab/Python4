import tkinter as tk
from tkinter import messagebox
from task_storage import load_tasks, add_task, complete_task
from printer import generate_pdf


class TaskHubGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("TaskHub")
        self.root.geometry("620x440")

        tk.Label(root, text="TaskHub — список завдань", font=("Arial", 16, "bold")).pack(pady=10)
        self.title_entry = tk.Entry(root, width=55)
        self.title_entry.pack(pady=5)
        self.title_entry.insert(0, "Введіть назву нового завдання")

        tk.Button(root, text="Додати завдання", command=self.add).pack(pady=4)
        self.task_list = tk.Listbox(root, width=78, height=13)
        self.task_list.pack(padx=10, pady=8)

        buttons = tk.Frame(root)
        buttons.pack(pady=5)
        tk.Button(buttons, text="Позначити виконаним", command=self.done).pack(side=tk.LEFT, padx=5)
        tk.Button(buttons, text="Оновити список", command=self.refresh).pack(side=tk.LEFT, padx=5)
        tk.Button(buttons, text="Створити PDF", command=self.print_report).pack(side=tk.LEFT, padx=5)
        self.refresh()

    def refresh(self):
        self.task_list.delete(0, tk.END)
        for task in load_tasks():
            self.task_list.insert(
                tk.END, f"{task['id']}. {task['title']} | {task['status']}"
            )

    def add(self):
        title = self.title_entry.get().strip()
        if not title or title == "Введіть назву нового завдання":
            messagebox.showwarning("Увага", "Введіть назву завдання.")
            return
        add_task(title)
        self.title_entry.delete(0, tk.END)
        self.refresh()

    def done(self):
        selection = self.task_list.curselection()
        if not selection:
            messagebox.showwarning("Увага", "Виберіть завдання зі списку.")
            return
        task = load_tasks()[selection[0]]
        complete_task(task["id"])
        self.refresh()

    def print_report(self):
        try:
            path = generate_pdf()
            messagebox.showinfo("Готово", f"PDF-звіт збережено:\n{path}")
        except Exception as error:
            messagebox.showerror("Помилка", str(error))


if __name__ == "__main__":
    window = tk.Tk()
    TaskHubGUI(window)
    window.mainloop()
