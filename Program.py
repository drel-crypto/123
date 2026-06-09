import tkinter as tk
from tkinter import messagebox


def pretty_number(value):
    """Красивый вывод: 25.0 -> 25, 25.5 -> 25.5"""
    if float(value).is_integer():
        return str(int(value))
    return str(value)


def calculate():
    text = entry.get().strip()

    if not text:
        result_label.config(text="Қате: Сан енгізіңіз!")
        return

    try:
        number = float(text)
        square = number ** 2
        cube = number ** 3

        result_text = (
            f"Нәтиже:\n"
            f"Сан: {pretty_number(number)}\n"
            f"Квадраты: {pretty_number(square)}\n"
            f"Кубы: {pretty_number(cube)}"
        )
        result_label.config(text=result_text)

    except ValueError:
        result_label.config(text="Қате: Сан енгізіңіз!")


# Окно
root = tk.Tk()
root.title("Санның квадраты мен кубы")
root.geometry("350x220")
root.resizable(False, False)

# Заголовок
title_label = tk.Label(root, text="Санды енгізіңіз:", font=("Arial", 12))
title_label.pack(pady=(15, 5))

# Поле ввода
entry = tk.Entry(root, font=("Arial", 12), justify="center")
entry.pack(pady=5)

# Кнопка
calc_button = tk.Button(root, text="Есептеу", font=("Arial", 12), command=calculate)
calc_button.pack(pady=10)

# Результат
result_label = tk.Label(root, text="Нәтиже:", font=("Arial", 12), justify="left")
result_label.pack(pady=10)

root.mainloop()