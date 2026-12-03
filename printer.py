from pathlib import Path
from datetime import datetime

import pandas as pd
import qrcode
from fpdf import FPDF

from task_storage import load_tasks

BASE_DIR = Path(__file__).parent
EXPORT_DIR = BASE_DIR / "exports"
FONT_PATH = BASE_DIR / "assets" / "DejaVuSans.ttf"


def generate_pdf(output_path=None):
    """Створює PDF-звіт зі списком завдань і QR-кодом."""
    tasks = load_tasks()
    EXPORT_DIR.mkdir(exist_ok=True)

    if output_path is None:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = EXPORT_DIR / f"tasks_report_{stamp}.pdf"
    else:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

    # Pandas використовується для зручного підрахунку статистики.
    columns = ["id", "title", "description", "status"]
    df = pd.DataFrame(tasks, columns=columns)

    if not FONT_PATH.exists():
        raise FileNotFoundError(
            "Не знайдено шрифт assets/DejaVuSans.ttf. "
            "Перевірте, чи розпаковано весь ZIP-архів."
        )

    qr_text = (
        "TaskHub | Звіт завдань\n"
        f"Дата створення: {datetime.now().strftime('%d.%m.%Y %H:%M')}\n"
        f"Усього завдань: {len(df)}\n"
        f"Виконано: {int((df['status'] == 'Виконано').sum()) if not df.empty else 0}\n"
        f"Не виконано: {int((df['status'] == 'Не виконано').sum()) if not df.empty else 0}"
    )
    qr = qrcode.make(qr_text)
    qr_path = EXPORT_DIR / "tasks_qr.png"
    qr.save(qr_path)

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.add_font("DejaVu", "", str(FONT_PATH))
    pdf.add_font("DejaVu", "B", str(FONT_PATH))
    pdf.set_font("DejaVu", "B", 18)
    pdf.cell(0, 12, "TaskHub - Звіт завдань", new_x="LMARGIN", new_y="NEXT", align="C")

    pdf.set_font("DejaVu", "", 10)
    pdf.cell(0, 8, f"Дата створення: {datetime.now().strftime('%d.%m.%Y %H:%M')}",
             new_x="LMARGIN", new_y="NEXT")
    total = len(df)
    done = int((df["status"] == "Виконано").sum()) if not df.empty else 0
    pending = total - done
    pdf.cell(0, 8, f"Усього: {total} | Виконано: {done} | Не виконано: {pending}",
             new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    if df.empty:
        pdf.cell(0, 10, "Список завдань порожній.", new_x="LMARGIN", new_y="NEXT")
    else:
        for _, task in df.iterrows():
            pdf.set_font("DejaVu", "B", 11)
            pdf.multi_cell(0, 7, f"#{int(task['id'])}. {str(task['title'])}")
            pdf.set_font("DejaVu", "", 10)
            pdf.multi_cell(0, 6, f"Опис: {str(task['description']) or '-'}")
            pdf.multi_cell(0, 6, f"Статус: {str(task['status'])}")
            pdf.ln(3)

    pdf.ln(3)
    pdf.set_font("DejaVu", "B", 11)
    pdf.cell(0, 8, "QR-код зі зведеною інформацією:", new_x="LMARGIN", new_y="NEXT")
    pdf.image(str(qr_path), w=35, h=35)

    pdf.output(str(output_path))
    return Path(output_path)
