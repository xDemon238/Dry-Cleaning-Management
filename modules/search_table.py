def search_table(root, table):
    import sqlite3
    from tkinter import ttk, Label, Button, Entry
    from modules.create_root import create_child_window

    translations = {
        'id': 'ID',
        'phone': 'Телефон',
        'client': 'Ім’я',
        'order_date': 'Дата замовлення',
        'worker': 'Працівник',
        'service_id': 'ID послуг',
        'service_name': 'Назва послуги',
        'name': 'Ім’я',
        'position': 'Посада',
        'all_orders': 'Всього замовлень',
        'service_count': 'Кількість послуг',
        'orders_info': 'Звіт по замовленням',
        'services_info': 'Звіт по послугам',
        'workers_info': 'Звіт по працівникам',
    }

    def open_database_and_display_table(db_path, table_name, child):
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = [description[1] for description in cursor.fetchall()]
        cursor.execute(f"SELECT * FROM {table_name}")
        rows = cursor.fetchall()

        translated_table_name = translations.get(table_name, table_name)

        Label(child, text=translated_table_name, font=("Arial", 15, 'bold', 'underline'), fg='#fff', bg='#303030').grid(
            row=0, column=0, columnspan=5, pady=10)

        style = ttk.Style()
        style.configure("TreeviewStyle",
                        background="#D9D9D9",
                        foreground="#000")
        style.configure("TreeviewStyle.Heading",
                        background="#404040",
                        foreground="#000",
                        font=("Arial", 10, 'bold'))
        style.layout("TreeviewStyle", [
            ('Treeview.treearea', {'sticky': 'nswe'})
        ])

        style.map("TreeviewStyle",
                  background=[("selected", "#303030")],
                  foreground=[("selected", "#fff")])

        tree = ttk.Treeview(child, columns=columns, show='headings', style="TreeviewStyle")
        from tkinter import StringVar

        search_vars = {}
        search_entries = []

        def clear_filters():
            for i in search_entries:
                i.delete(0, 'end')
            update_tree()

        def update_tree():
            filters = [f"{col} LIKE ?" for col in search_vars if search_vars[col].get()]
            values = [f"%{search_vars[col].get()}%" for col in search_vars if search_vars[col].get()]

            if not filters:
                cursor.execute(f"SELECT * FROM {table_name}")
            else:
                query = f"SELECT * FROM {table_name} WHERE " + " AND ".join(filters)
                cursor.execute(query, values)

            rows = cursor.fetchall()

            for item in tree.get_children():
                tree.delete(item)

            for i, row in enumerate(rows):
                tag = 'even' if i % 2 == 1 else 'odd'
                tree.insert("", "end", values=row, tags=(tag,))

        for col in columns:
            search_var = StringVar()
            search_vars[col] = search_var
            entry = Entry(child, textvariable=search_var, font=("Arial", 10))
            entry.grid(row=2, column=columns.index(col), padx=5, pady=5, sticky="ew")
            entry.bind("<KeyRelease>", lambda event: update_tree())
            search_entries.append(entry)

        tree.grid(row=3, column=0, columnspan=len(columns), sticky="nsew")

        for col in columns:
            translated_col_name = translations.get(col, col)
            tree.heading(col, text=translated_col_name)
            tree.column(col, anchor='center', stretch=True)

        tree.tag_configure('even', background='#EEEEEE', foreground='#000')
        tree.tag_configure('odd', background='#D2D2D2', foreground='#000')

        for i, row in enumerate(rows):
            tag = 'even' if i % 2 == 1 else 'odd'
            tree.insert("", "end", values=row, tags=(tag,))

        tree.grid(row=1, column=0, columnspan=5, sticky="nsew")

        def resize_columns(event):
            total_width = event.width
            num_columns = len(columns)
            column_width = total_width // num_columns

            for col in columns:
                tree.column(col, width=column_width)

        tree.bind("<Configure>", resize_columns)

        delete_button = Button(child, text=f"Очистити фільтри", bg="#404040", fg="#fff",
                               font=("Arial", 13, 'bold'),
                               command=clear_filters)
        last_column = len(columns) - 1
        delete_button.grid(row=3, column=last_column, padx=5, pady=10, sticky="ew")
        child.grid_rowconfigure(1, weight=1)
        child.grid_columnconfigure(0, weight=1)

    child, canvas = create_child_window(root, 750, 400, '#303030', translations.get(table, table))
    child.resizable(True, True)
    canvas.destroy()

    button = Button(child, text="⬅️", command=lambda: child.destroy(), bg="#404040", fg="#fff",
                    font=("Arial", 15, "bold"))
    button.grid(row=0, column=0, padx=5, pady=5, sticky="nw")
    open_database_and_display_table("dry_cleaning.db", table, child)
