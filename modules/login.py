import sqlite3
import hashlib
import os
from tkinter import *
from tkinter import messagebox
from modules.create_root import create_root, create_child_window

path_to_bd = 'users.db'


def hash_password(password: str, salt: bytes = None) -> tuple[str, str]:
    if salt is None:
        salt = os.urandom(16)

    hashed = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return hashed.hex(), salt.hex()


def verify_password(password: str, stored_hash: str, stored_salt: str) -> bool:
    salt = bytes.fromhex(stored_salt)
    new_hash, _ = hash_password(password, salt)
    return new_hash == stored_hash


def create_db():
    conn = sqlite3.connect(path_to_bd)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT,               -- Зберігає хеш пароля
            salt TEXT                    -- Зберігає унікальну сіль
        )
    ''')
    conn.commit()
    conn.close()


def authorization():
    create_db()

    def register_user():
        def submit_register():
            username = username_entry.get()
            password = password_entry.get()
            if not username or not password:
                messagebox.showerror("Помилка", "Заповніть усі поля!")
                return

            conn = sqlite3.connect(path_to_bd)
            c = conn.cursor()

            c.execute("SELECT * FROM users WHERE username=?", (username,))
            if c.fetchone():
                messagebox.showerror("Помилка", "Користувач вже існує!")
            else:
                # Хешуємо пароль перед збереженням
                hashed_password, salt = hash_password(password)
                c.execute("INSERT INTO users (username, password, salt) VALUES (?, ?, ?)",
                          (username, hashed_password, salt))
                conn.commit()
                messagebox.showinfo("Успіх", "Реєстрація прошла успішно!")
                child.destroy()
            conn.close()

        child, canvas = create_child_window(root, 320, 190, '#787878', 'Реєстрація')

        title_label = Label(child, text='Реєстрація', font=('Arial', 21, 'bold'), bg='#787878', fg='#fff')
        username_label = Label(child, text='Ім\'я користувача:', font=('Arial', 13, 'underline'), bg='#787878',
                               fg='#fff')
        username_entry = Entry(child, bg='#272727', fg='#fff', font=('Arial', 13), insertbackground='#fff')

        password_label = Label(child, text='Пароль:', font=('Arial', 13, 'underline'), bg='#787878', fg='#fff')
        password_entry = Entry(child, bg='#272727', fg='#fff', font=('Arial', 13), insertbackground='#fff', show="*")

        submit_register_button = Button(child, text="Реєстрація", bg='#303030', fg='#fff', command=submit_register)

        canvas.create_window(0, 0, width=320, height=50, anchor=NW, window=title_label)
        canvas.create_window(7, 55, width=140, height=20, anchor=NW, window=username_label)
        canvas.create_window(2, 85, width=156, height=30, anchor=NW, window=username_entry)
        canvas.create_window(167, 55, width=140, height=20, anchor=NW, window=password_label)
        canvas.create_window(162, 85, width=156, height=30, anchor=NW, window=password_entry)
        canvas.create_window(83, 132, width=154, height=34, anchor=NW, window=submit_register_button)

    def submit_login():
        username = username_entry.get()
        password = password_entry.get()

        conn = sqlite3.connect(path_to_bd)
        c = conn.cursor()

        c.execute("SELECT password, salt FROM users WHERE username=?", (username,))
        row = c.fetchone()
        conn.close()

        if row:
            stored_hash, stored_salt = row
            if verify_password(password, stored_hash, stored_salt):
                messagebox.showinfo("Успіх", "Ви ввійшли!")
                root.destroy()
                return

        messagebox.showerror("Помилка", "Неправильне ім'я користувача або пароль!")

    root, canvas = create_root(320, 190, '#303030', 'Dry Cleaning')

    title_label = Label(root, text='Авторизація', font=('Arial', 21, 'bold'), bg='#2D2D2D', fg='#fff')
    username_label = Label(root, text='Ім\'я користувача:', font=('Arial', 13, 'underline'), bg='#303030', fg='#fff')
    username_entry = Entry(root, bg='#272727', fg='#fff', font=('Arial', 13), insertbackground='#fff')

    password_label = Label(root, text='Пароль:', font=('Arial', 13, 'underline'), bg='#303030', fg='#fff')
    password_entry = Entry(root, bg='#272727', fg='#fff', font=('Arial', 13), insertbackground='#fff', show="*")

    login_button = Button(root, text="Увійти", bg='#303030', fg='#fff', command=submit_login)
    register_button = Button(root, text="Реєстрація", bg='#303030', fg='#9D9D9D', bd=0, activeforeground='#fff',
                             activebackground='#303030', command=register_user)

    canvas.create_window(0, 0, width=320, height=50, anchor=NW, window=title_label)
    canvas.create_window(7, 55, width=140, height=20, anchor=NW, window=username_label)
    canvas.create_window(2, 85, width=156, height=30, anchor=NW, window=username_entry)
    canvas.create_window(167, 55, width=140, height=20, anchor=NW, window=password_label)
    canvas.create_window(162, 85, width=156, height=30, anchor=NW, window=password_entry)
    canvas.create_window(83, 132, width=154, height=34, anchor=NW, window=login_button)
    canvas.create_window(103, 170, width=114, height=17, anchor=NW, window=register_button)

    root.mainloop()