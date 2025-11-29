import tkinter as tk
from tkinter import messagebox, scrolledtext, filedialog, PhotoImage, BitmapImage
import os
import sys

punctuation_marks = {",", ".", "!", "_", "-", "?", "+", "—", "(", ")", "«", "»", "\""}

def split_by_chars(string_to_divide, chars):
    a = []

    new_str = ""
    for char in string_to_divide:
        if char not in chars:
            new_str += char
        elif new_str:
            a.append(new_str)
            new_str = ""

    if new_str:
        a.append(new_str)

    return a

def sort_words(): # функция, принимающая на вход строку и массив символов, возвращает массив подстрок. Массив символов будет содержать символы, которые будут разделять строку на подстроки.
    words = []
    for word in words_text.get("1.0", tk.END).strip().split():
        new_words = split_by_chars(word, punctuation_marks)

        if new_words:
            words.extend(new_words)
    words.sort(key=lambda x: x.lower())
    if not words:
        messagebox.showinfo("Некорректно введённые данные", "ошибка:  Некорректно введённые данные")
    sort_text_result.configure(state="normal")
    sort_text_result.delete("1.0", tk.END)
    sort_text_result.insert("1.0", "\n".join(words))
    sort_text_result.configure(state="disabled")

def clean_words(): # Сортирует слова, находящиеся в поле ввода и возвращает результат в поле «отсортированные слова»
    words_text.delete("1.0", tk.END)
    sort_text_result.configure(state="normal")
    sort_text_result.delete("1.0", tk.END)
    sort_text_result.configure(state="disabled")

def load_file(): # вызывает окно выбора файла, с последующей загрузкой его содержимого
    file_path = filedialog.askopenfilename(
        initialdir="./",
        title="Выберете файл",
        filetypes=(("Текстовые файлы", "*.txt"), )
    )
    if file_path:
        text_to_paste = ""
        with open(file_path, "r", encoding="utf-8") as file:
            text_to_paste = file.read()
        
        words_text.delete("1.0", tk.END)
        words_text.insert("1.0", text_to_paste.strip())
        
def help_button_click(): # Вызывает окно, объясняющая работу программы при нажати кнопки справка
    messagebox.showinfo("Справка", "Программа \"Сортировка слов\".\nРазработана для сортировки слов столбиком.\n\nДля использования необходимо ввести предложение в поле ввода, над которым написано \"Слова:\", далее нажатие кнопки \"Сортировать\" выполнит сортировку слов и выведет результат в поле ниже.\n\nТакже можно загрузить текст из файла. Для этого необходимо нажать \"Загрузить из файла\" и в открывшемся окне выбрать файл формата \".txt\". После выбора файла текст из файла будет скопирован в поле ввода.\n\nОчистить результат сортировки и текст можно с помощью кнопки \"Очистить\".\n\nРазработана компанией \"МСДор\".\nВерсия программы: 1.0")

def resource_path(relative_path):
    try:
        base_path = getattr(sys, "_MEIPASS")
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


screen_size = None
if os.name == "nt":
    screen_size = "600x440"
else:
    screen_size = "660x510"

root = tk.Tk()
root.title("Сортировщик слов")
root.geometry(screen_size)
root.configure(background='LightGoldenrod3')
root.resizable(False, False)
if os.name == "nt":
    icon_path = resource_path('logo.ico')
else:
    icon_path = resource_path('logo.png')

if icon_path is not None and os.path.exists(icon_path):
    if os.name == "nt":
        root.iconbitmap(icon_path)
    else:
        icon = PhotoImage(file=icon_path)
        root.iconphoto(False, icon)
else:
    print("Не найдена иконка")

help_button = tk.Button(text="Справка", background='DarkOrange2', command=help_button_click)
help_button.grid(row=0, column=0, sticky="nw")

title_label = tk.Label(text="Сортировка слов по алфавиту", background='LightGoldenrod3', font=("Arial", 14, "bold"))
title_label.grid(row=1, column=0, columnspan=4)

words_label = tk.Label(text="Слова: ", background='LightGoldenrod3')
words_label.grid(row=2, column=0, pady=15)
words_text = scrolledtext.ScrolledText(width=52, height=8)
words_text.grid(row=2, column=1, columnspan=3)

sort_button = tk.Button(text="Сортировать", background='DarkOrange2', command=sort_words, width=13)
sort_button.grid(row=3, column=1, padx=5, pady=12)
clean_button = tk.Button(text="Очистить", background='DarkOrange2', command=clean_words, width=13)
clean_button.grid(row=3, column=2, padx=5, pady=12)
loadfromfile_button = tk.Button(text="Загрузить из файла", background='DarkOrange2', command=load_file, width=16)
loadfromfile_button.grid(row=3, column=3, padx=5, pady=12)

sort_result_label = tk.Label(text="Отсортированные слова:", background='LightGoldenrod3')
sort_result_label.grid(row=4, column=0)
sort_text_result = scrolledtext.ScrolledText(state="disabled", width=52, height=11)
sort_text_result.grid(row=4, column=1, columnspan=3)

root.mainloop()
