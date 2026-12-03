import streamlit as st
import pandas as pd
from task_storage import load_tasks, add_task, complete_task, delete_task
from printer import generate_pdf

st.set_page_config(page_title="TaskHub", page_icon="📋", layout="wide")
st.title("📋 TaskHub — керування завданнями")
st.write("Простий застосунок для створення, перегляду та друку списку завдань.")

tasks = load_tasks()
df = pd.DataFrame(tasks)

col1, col2, col3 = st.columns(3)
col1.metric("Усього завдань", len(tasks))
col2.metric("Виконано", sum(t["status"] == "Виконано" for t in tasks))
col3.metric("Не виконано", sum(t["status"] == "Не виконано" for t in tasks))

st.subheader("Додати завдання")
with st.form("add_task_form", clear_on_submit=True):
    title = st.text_input("Назва завдання")
    description = st.text_area("Опис")
    submitted = st.form_submit_button("Додати")
    if submitted:
        if title.strip():
            add_task(title.strip(), description.strip())
            st.success("Завдання додано.")
            st.rerun()
        else:
            st.warning("Введіть назву завдання.")

st.subheader("Список завдань")
if tasks:
    st.dataframe(df, use_container_width=True, hide_index=True)
    task_ids = [task["id"] for task in tasks]
    selected_id = st.selectbox("Оберіть номер завдання для зміни статусу або видалення", task_ids)
    left, right = st.columns(2)
    if left.button("Позначити виконаним"):
        complete_task(selected_id)
        st.rerun()
    if right.button("Видалити завдання"):
        delete_task(selected_id)
        st.rerun()
else:
    st.info("Поки що завдань немає. Додайте перше завдання вище.")

st.subheader("PDF-звіт")
if st.button("Створити PDF-звіт"):
    try:
        pdf_path = generate_pdf()
        with open(pdf_path, "rb") as file:
            st.download_button(
                "Завантажити PDF",
                data=file.read(),
                file_name=pdf_path.name,
                mime="application/pdf"
            )
        st.success("Звіт створено. Натисніть кнопку завантаження.")
    except Exception as error:
        st.error(f"Не вдалося створити звіт: {error}")
