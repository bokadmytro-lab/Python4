# TaskHub — сервіс друку PDF-звіту

Навчальний Python-проєкт для керування завданнями. Реалізовано збереження завдань у JSON, кілька способів запуску, а також сервіс `Printer`, який створює PDF-звіт зі статусами завдань і QR-кодом.

## 1. Що є в проєкті

- `task_storage.py` — додавання, читання, завершення та видалення завдань.
- `printer.py` — створення PDF-звіту, підрахунок статистики через Pandas та генерація QR-коду.
- `main.py` — консольний режим із командами `list`, `add`, `done`, `delete`, `print`, `exit`.
- `cli_argparse.py` — командний інтерфейс на `argparse`.
- `cli_click.py` — командний інтерфейс на `Click`.
- `cli_typer.py` — командний інтерфейс на `Typer`.
- `gui.py` — графічний інтерфейс на Tkinter із кнопкою створення PDF.
- `app.py` — основний вебзастосунок Streamlit.
- `pages/` — окремі сторінки Streamlit для керування завданнями та PDF-звіту.
- `tasks.json` — локальне збереження завдань.
- `assets/DejaVuSans.ttf` — шрифт для коректного відображення українських літер у PDF.
- `exports/` — сюди зберігаються створені PDF-звіти та QR-код.

## 2. Встановлення у Windows

1. Розпакуйте ZIP-архів.
2. Відкрийте папку `TaskHub_Print_Service` у Visual Studio Code.
3. Відкрийте термінал: **Terminal → New Terminal**.
4. Переконайтеся, що термінал відкритий саме в папці проєкту.
5. Створіть віртуальне середовище:

```powershell
py -m venv .venv
```

6. Активуйте його:

```powershell
.\.venv\Scripts\Activate.ps1
```

Якщо PowerShell забороняє активацію, виконайте для поточного вікна термінала:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

7. Встановіть бібліотеки:

```powershell
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

> Якщо команда `pip install -r requirements.txt` повідомляє, що файл не знайдено, перевірте, чи ви відкрили термінал у кореневій папці проєкту. У цій папці мають бути `requirements.txt`, `main.py` та `app.py`.

## 3. Запуск різних версій

### Консольний режим із REPL

```powershell
py main.py
```

Доступні команди:
- `list` — показати завдання;
- `add` — додати завдання;
- `done` — позначити завдання виконаним;
- `delete` — видалити завдання;
- `print` — створити PDF-звіт;
- `exit` — завершити програму.

### Варіант argparse

```powershell
py cli_argparse.py list
py cli_argparse.py add "Підготувати лабораторну" --description "Завершити TaskHub"
py cli_argparse.py done 1
py cli_argparse.py print
```

### Варіант Click

```powershell
py cli_click.py list
py cli_click.py add "Підготувати лабораторну" --description "Завершити TaskHub"
py cli_click.py done 1
py cli_click.py print
```

### Варіант Typer

```powershell
py cli_typer.py list
py cli_typer.py add "Підготувати лабораторну" --description "Завершити TaskHub"
py cli_typer.py done 1
py cli_typer.py print
```

### Графічний інтерфейс Tkinter

```powershell
py gui.py
```

У вікні можна додати завдання, оновити список, позначити завдання виконаним і створити PDF-звіт.

### Вебзастосунок Streamlit

```powershell
py -m streamlit run app.py
```

Після запуску Streamlit відкриє вебсторінку у браузері. У бічному меню доступні сторінки керування завданнями та PDF-звіту.

## 4. Результат роботи Printer

Після виконання команди `print` або натискання кнопки PDF створюється файл у папці `exports`. У звіті є:
- заголовок і дата створення;
- загальна кількість завдань;
- кількість виконаних і невиконаних завдань;
- назва, опис і статус кожного завдання;
- QR-код зі зведеною інформацією про звіт.

Українські символи в PDF підтримуються шрифтом DejaVuSans.

## 5. Перевірка

1. Запустіть `py main.py`.
2. Введіть `add` і створіть одне або два тестові завдання.
3. Введіть `list`, щоб переглянути список.
4. Введіть `done` та номер одного завдання.
5. Введіть `print`.
6. Відкрийте папку `exports` і перевірте PDF-файл.

## 6. Важливо

Усі режими використовують один файл `tasks.json`, тому завдання, створені в консолі, графічному інтерфейсі або вебзастосунку, доступні в інших режимах. Не видаляйте `assets/DejaVuSans.ttf`: він потрібний для українського тексту у PDF.
