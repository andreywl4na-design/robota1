import sqlite3
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk

# ---------------------------------
# Створення бази даних
# ---------------------------------

conn = sqlite3.connect("weather.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS weather (
    datetime TEXT,
    temperature TEXT
)
""")

conn.commit()

# ---------------------------------
# Функція отримання температури
# ---------------------------------

def get_weather():
    try:
        url = "https://sinoptik.ua/погода-дніпро"

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers)

        soup = BeautifulSoup(response.text, "html.parser")

        temp = soup.find("p", class_="today-temp")

        if temp:
            temperature = temp.text.strip()
        else:
            temperature = "Невідомо"

        current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute(
            "INSERT INTO weather (datetime, temperature) VALUES (?, ?)",
            (current_datetime, temperature)
        )

        conn.commit()

        table.insert("", "end", values=(current_datetime, temperature))

        messagebox.showinfo("Успіх", "Дані успішно додані до бази даних!")

    except Exception as e:
        messagebox.showerror("Помилка", str(e))

# ---------------------------------
# Вікно програми
# ---------------------------------

root = tk.Tk()
root.title("Погода та база даних")
root.geometry("700x400")
root.resizable(False, False)

# Заголовок
label = tk.Label(
    root,
    text="Програма погоди",
    font=("Arial", 20, "bold")
)
label.pack(pady=10)

# Кнопка
button = tk.Button(
    root,
    text="Отримати температуру",
    font=("Arial", 14),
    command=get_weather,
    bg="lightblue"
)
button.pack(pady=10)

# Таблиця
columns = ("datetime", "temperature")


table = ttk.Treeview(root, columns=columns, show="headings")

# Заголовки

table.heading("datetime", text="Дата і час")
table.heading("temperature", text="Температура")

# Розміри колонок

table.column("datetime", width=350)
table.column("temperature", width=200)

# Завантаження даних з БД
cursor.execute("SELECT * FROM weather")
rows = cursor.fetchall()

for row in rows:
    table.insert("", "end", values=row)


table.pack(pady=20, fill="both", expand=True)

# Запуск програми
root.mainloop()

# Закриття БД
conn.close()
