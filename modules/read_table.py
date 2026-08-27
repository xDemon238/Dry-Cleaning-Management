from datetime import datetime


def read_table(root, table):
    import sqlite3
    from tkinter import ttk, Label, Button, Toplevel, Entry, Text, Frame, Checkbutton, IntVar
    from modules.create_root import create_child_window

    translations = {
        'id': 'ID',
        'full_name': 'Ім’я',
        'phone': 'Телефон',
        'client': 'Ім’я',
        'order_date': 'Дата замовлення',
        'completion_date': 'Дата виконання',
        'status': 'Статус замовлення',
        'details_id': 'ID деталей',
        'order_id': 'ID замовлення',
        'client_id': 'ID клієнта',
        'worker_id': 'ID працівника',
        'service_id': 'ID послуг',
        'service_quantity': 'Кількість послуг',
        'total_price': 'Сума послуг',
        'description': 'Опис',
        'name': 'Ім’я',
        'position': 'Посада',
        'service_name': 'Назва',
        'orders': 'Замовлення',
        'services': 'Послуги',
        'workers': 'Працівники',
        'clients': 'Клієнти',
        'details': 'Деталі',
        'add_orders': 'замовлення',
        'add_services': 'послугу',
        'add_workers': 'працівника',
        'add_clients': 'клієнта',
        'add_details': 'деталі',
        'price': 'Ціна послуги'
    }

    def connect_delete(row_data, table_name):
        id = row_data[0]
        conn = sqlite3.connect("dry_cleaning.db")
        cursor = conn.cursor()
        cursor.execute(f"DELETE FROM {table_name} WHERE id = ?", (id,))

        conn.commit()
        conn.close()

    def open_database_and_display_table(db_path, table_name, child):
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = [description[1] for description in cursor.fetchall()]
        cursor.execute(f"SELECT * FROM {table_name}")
        rows = cursor.fetchall()

        translated_table_name = translations.get(table_name, table_name)

        Label(child, text=translated_table_name, font=("Arial", 15, 'bold', 'underline'), fg='#fff', bg='#303030').grid(
            row=0, column=0, columnspan=2, pady=10)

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

        for col in columns:
            translated_col_name = translations.get(col, col)
            tree.heading(col, text=translated_col_name)
            tree.column(col, anchor='center', stretch=True)

        tree.tag_configure('even', background='#EEEEEE', foreground='#000')
        tree.tag_configure('odd', background='#D2D2D2', foreground='#000')

        for i, row in enumerate(rows):
            tag = 'even' if i % 2 == 1 else 'odd'
            tree.insert("", "end", values=row, tags=(tag,))

        tree.grid(row=1, column=0, columnspan=2, sticky="nsew")

        def resize_columns(event):
            total_width = event.width
            num_columns = len(columns)
            column_width = total_width // num_columns

            for col in columns:
                tree.column(col, width=column_width)

        def edit_row(event):
            selected_item = tree.focus()
            if not selected_item:
                return

            row_data = tree.item(selected_item)['values']
            child_child, canvas = create_child_window(child, 290, 300, '#303030', 'Редагування')
            canvas.destroy()

            entries = {}

            max_width = 0
            for i, col in enumerate(columns):
                max_width = max(max_width, len(translations.get(col, col)) * 10)

            for i, col in enumerate(columns):
                Label(child_child, text=f"{translations.get(col, col)}:", font=('Arial', 11, 'bold'), fg='#fff',
                      bg='#303030').grid(row=i, column=0, padx=5, pady=5)
                entry = Entry(child_child, bg='#232323', fg='#fff', font=('Arial', 11), selectforeground='#000',
                              selectbackground='#fff', insertbackground='#CCCCCC')
                entry.grid(row=i, column=1, padx=5, pady=5)
                entry.insert(0, row_data[i])
                entries[col] = entry

            width = max_width + 190
            height = len(columns) * 30 + 75
            child_child.geometry(f"{width}x{height}")
            child_child.resizable(True, True)
            child_child.update_idletasks()

            def save_changes():
                updated_values = [entries[col].get() for col in columns]
                id_value = row_data[0]

                conn = sqlite3.connect("dry_cleaning.db")
                cursor = conn.cursor()

                set_clause = ", ".join([f"{col} = ?" for col in columns[1:]])
                query = f"UPDATE {table_name} SET {set_clause} WHERE id = ?"
                cursor.execute(query, (*updated_values[1:], id_value))
                conn.commit()
                conn.close()

                tree.item(selected_item, values=updated_values)
                child_child.destroy()

            Button(child_child, text="Зберегти", bg="#CCCCCC", fg='#000', font=('Arial', 13, 'bold'),
                   command=save_changes).grid(row=len(columns), column=0, columnspan=2, pady=10)

        tree.bind("<Double-1>", edit_row)
        tree.bind("<Configure>", resize_columns)
        bind_delete_key(tree, table_name)

        def add_record(table_name, child):
            child_child, canvas = create_child_window(child, 290, 300, '#303030', 'Додати запис')
            canvas.destroy()

            entries = {}

            max_width = 0
            for i, col in enumerate(columns):
                max_width = max(max_width, len(translations.get(col, col)) * 10)

            for i, col in enumerate(columns):
                Label(child_child, text=f"{translations.get(col, col)}:", font=('Arial', 11, 'bold'), fg='#fff',
                      bg='#303030').grid(row=i, column=0, padx=5, pady=5)
                entry = Entry(child_child, bg='#232323', fg='#fff', font=('Arial', 11), selectforeground='#000',
                              selectbackground='#fff', insertbackground='#CCCCCC', disabledforeground='#fff',
                              disabledbackground='#000')
                entry.grid(row=i, column=1, padx=5, pady=5)
                entries[col] = entry
                if col == 'id':
                    cursor.execute(f"SELECT MAX(id) FROM {table_name}")
                    last_id = cursor.fetchone()[0]
                    last_id = last_id + 1 if last_id else 1
                    entry.insert(0, str(last_id))
                    entry.config(state='disabled')

            width = max_width + 190
            height = len(columns) * 30 + 75
            child_child.geometry(f"{width}x{height}")
            child_child.resizable(True, True)
            child_child.update_idletasks()

            def save_new_record():
                new_values = [entries[col].get() for col in columns]
                conn = sqlite3.connect("dry_cleaning.db")
                cursor = conn.cursor()

                placeholders = ", ".join(["?" for _ in columns])
                for i in range(len(new_values)):
                    if not new_values[i]:
                        if columns[i] == 'price':
                            new_values[i] = 0.0
                        elif not new_values[i]:
                            new_values[i] = None

                query = f"INSERT INTO {table_name} ({', '.join(columns)}) VALUES ({placeholders})"
                cursor.execute(query, new_values)
                conn.commit()
                conn.close()

                tree.insert("", "end", values=new_values)
                child_child.destroy()

            Button(child_child, text="Додати", bg="#CCCCCC", fg='#000', font=('Arial', 13, 'bold'),
                   command=save_new_record).grid(row=len(columns), column=0, columnspan=2, pady=10)

        def delete_record(table_name, child):
            selected_item = tree.focus()
            if not selected_item:
                return

            row_data = tree.item(selected_item)['values']
            connect_delete(row_data, table_name)

            tree.delete(selected_item)

        def add_order():
            global services_vars
            services_vars = []

            add_order_window = Toplevel(child)
            add_order_window.title('Додати замовлення')
            add_order_window.configure(bg="#303030")

            Label(add_order_window, text="Ім'я:", font=("Arial", 11, 'bold'), fg='#fff', bg='#303030').grid(
                row=0, column=0, padx=5, pady=5)
            client_name_entry = Entry(add_order_window, bg='#232323', fg='#fff', font=('Arial', 11),
                                      insertbackground='#fff')
            client_name_entry.grid(row=0, column=1, padx=5, pady=5)

            Label(add_order_window, text="Номер:", font=("Arial", 11, 'bold'), fg='#fff', bg='#303030').grid(
                row=1, column=0, padx=5, pady=5)
            phone_entry = Entry(add_order_window, bg='#232323', fg='#fff', font=('Arial', 11), insertbackground='#fff')
            phone_entry.grid(row=1, column=1, padx=5, pady=5)

            Label(add_order_window, text="Опис:", font=("Arial", 11, 'bold'), fg='#fff', bg='#303030').grid(row=0,
                                                                                                            column=2,
                                                                                                            padx=5,
                                                                                                            pady=5,
                                                                                                            sticky="n")
            description_text = Text(add_order_window, width=20, height=8, wrap="word", bg='#232323', fg='#fff',
                                    font=("Arial", 11), insertbackground='#fff')
            description_text.grid(row=1, column=2, rowspan=3, padx=5, pady=5, sticky="n")

            order_date = datetime.now().strftime("%Y-%m-%d")

            Label(add_order_window, text="Працівник:", font=("Arial", 11, 'bold'), fg='#fff', bg='#303030').grid(row=3,
                                                                                                                 column=0,
                                                                                                                 padx=5,
                                                                                                                 pady=5)
            employee_combo = ttk.Combobox(add_order_window, state="readonly", font=("Arial", 11), background="#232323",
                                          foreground="#fff")
            employee_combo.grid(row=3, column=1, padx=5, pady=5)

            conn = sqlite3.connect("dry_cleaning.db")
            cursor = conn.cursor()
            cursor.execute("SELECT id, name FROM workers")
            workers = cursor.fetchall()
            employee_combo['values'] = [f"{emp[1]} (ID {emp[0]})" for emp in workers]
            conn.close()

            def open_services_window():
                services_window = Toplevel(add_order_window)
                services_window.configure(bg="#303030")
                services_window.title("Вибір послуг:")
                services_window.resizable(False, False)

                services_frame = Frame(services_window, bg="#303030")
                services_frame.pack(padx=5, pady=5, fill='both', expand=True)

                conn = sqlite3.connect("dry_cleaning.db")
                cursor = conn.cursor()
                cursor.execute("SELECT id, service_name, price FROM services")
                services = cursor.fetchall()
                conn.close()

                services_total_price_var = IntVar(value=0)

                def update_services_total_price():
                    total_price = sum(price for var, _, price in services_vars if var.get() == 1)
                    services_total_price_var.set(total_price)
                    total_price_var.set(total_price)

                for idx, service in enumerate(services):
                    var = IntVar()
                    chk = Checkbutton(services_frame, text=f"{service[1]} - {service[2]} грн", variable=var,
                                      command=update_services_total_price, font=("Arial", 11), background="#303030",
                                      fg="#fff", activeforeground="#fff", activebackground="#303030",
                                      selectcolor='#000')
                    chk.grid(row=idx, column=0, sticky="w", padx=5, pady=5)
                    services_vars.append((var, service[0], service[2]))

                Label(services_window, text="Загальна сума:", font=("Arial", 11, 'bold'), fg='#fff', bg='#303030').pack(
                    pady=5)
                services_total_price_label = Label(services_window, textvariable=services_total_price_var,
                                                   font=("Arial", 11), fg='#fff', bg='#303030')
                services_total_price_label.pack(pady=5)
                Button(services_window, text="Закрити", command=services_window.destroy, bg="#404040", fg='#fff',
                       font=("Arial", 11, 'bold')).pack(pady=10)
                services_window.update_idletasks()
                window_width = services_window.winfo_width()
                window_height = services_window.winfo_height()
                screen_width = services_window.winfo_screenwidth()
                screen_height = services_window.winfo_screenheight()
                position_top = int(screen_height / 2 - window_height / 2)
                position_left = int(screen_width / 2 - window_width / 2)
                services_window.geometry(f'{window_width}x{window_height}+{position_left}+{position_top}')

            Button(add_order_window, text="Вибір послуг", command=open_services_window, bg="#404040", fg="#fff",
                   font=("Arial", 13, 'bold')).grid(row=4, column=0, columnspan=2, padx=5, pady=5)

            total_price_var = IntVar(value=0)
            Label(add_order_window, text="Загальна сума:", font=("Arial", 11, 'bold'), fg='#fff', bg='#303030').grid(
                row=5, column=0, padx=5, pady=5)
            total_price_label = Label(add_order_window, textvariable=total_price_var, font=("Arial", 11), fg='#fff',
                                      bg='#303030')
            total_price_label.grid(row=5, column=1, padx=5, pady=5)

            def save_order():
                client_name = client_name_entry.get() or None
                phone = phone_entry.get() or None
                worker_id = employee_combo.get().split(" (ID ")[-1].strip(")") or None
                description = description_text.get("1.0", "end-1c") or None

                selected_services = [(service_id, price) for var, service_id, price in services_vars if var.get() == 1]
                total_price = sum(price for _, price in selected_services)
                service_ids = ','.join(str(service_id) for service_id, _ in selected_services)

                conn = sqlite3.connect("dry_cleaning.db")
                cursor = conn.cursor()
                cursor.execute("INSERT INTO clients (client, phone) VALUES (?, ?)", (str(client_name), str(phone)))
                client_id = cursor.lastrowid

                cursor.execute("SELECT MAX(id) FROM orders")
                last_order_id = cursor.fetchone()[0] or 0
                order_id = last_order_id + 1

                if not service_ids:
                    service_ids = None

                cursor.execute(
                    "INSERT INTO details (order_id, client_id, worker_id, service_id, service_quantity, total_price, description) VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (str(order_id), str(client_id), str(worker_id), str(service_ids), str(len(selected_services)),
                     total_price, str(description)))

                cursor.execute(
                    "INSERT INTO orders (client, phone, order_date, completion_date, status, total_price, details_id) VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (str(client_name), str(phone), str(order_date), None, "Очікування", total_price,
                     str(cursor.lastrowid)))

                cursor.execute(
                    "INSERT INTO orders_info (client, phone, worker, service_count, order_date) VALUES (?, ?, ?, ?, ?)",
                    (str(client_name), str(phone), str(employee_combo.get()) or None, str(len(service_ids.split(','))),
                     str(order_date)))

                id_worker = str(employee_combo.get().split(' ')[-1].replace(')', '')) or None
                cursor.execute("SELECT phone FROM workers WHERE id = ?", (id_worker,))
                result = cursor.fetchone()
                phone_worker = result[0] if result else None

                cursor.execute("SELECT position FROM workers WHERE id = ?", (id_worker,))
                result = cursor.fetchone()
                position_worker = result[0] if result else None

                cursor.execute("SELECT * FROM orders_info WHERE worker = ?", (str(employee_combo.get()) or None,))
                result = cursor.fetchall()

                cursor.execute(
                    "INSERT INTO workers_info (name, phone, position, all_orders, order_date) VALUES (?, ?, ?, ?, ?)",
                    (str(employee_combo.get()) or None, str(phone_worker), str(position_worker), str(len(result)),
                     str(order_date)))

                services_id_list = service_ids.split(',') if service_ids else []
                for i in services_id_list:
                    cursor.execute("SELECT service_name FROM services WHERE id = ?", (i,))
                    result = cursor.fetchone()
                    services_name = result[0] if result else None

                    cursor.execute(
                        "INSERT INTO services_info (service_name, client, worker, service_id, order_date) VALUES (?, ?, ?, ?, ?)",
                        (str(services_name), str(client_name), str(employee_combo.get()) or None, i, str(order_date)))

                conn.commit()
                conn.close()

                tree.insert("", "end",
                            values=[order_id, client_name, phone, order_date, None, "Очікування", total_price,
                                    cursor.lastrowid])
                add_order_window.destroy()

            save_button = Button(add_order_window, text="Зберегти", command=save_order, bg="#404040", fg="#fff",
                                 font=("Arial", 13, 'bold'))
            save_button.grid(row=6, column=0, columnspan=2, padx=5, pady=10, sticky="nsew")

            cancel_button = Button(add_order_window, text="Скасувати", command=add_order_window.destroy, bg="#404040",
                                   fg="#fff", font=("Arial", 13, 'bold'))
            cancel_button.grid(row=6, column=2, columnspan=2, padx=5, pady=10, sticky="nsew")

            add_order_window.update_idletasks()
            window_width = add_order_window.winfo_width()
            window_height = add_order_window.winfo_height()
            screen_width = add_order_window.winfo_screenwidth()
            screen_height = add_order_window.winfo_screenheight()
            position_top = int(screen_height / 2 - window_height / 2)
            position_left = int(screen_width / 2 - window_width / 2)
            add_order_window.geometry(f'{window_width}x{window_height}+{position_left}+{position_top}')

        if table_name in ['clients', 'orders', 'details', 'workers', 'services']:
            edit_table_name = translations.get(f'add_{table_name}', f'add_{table_name}')

            if table_name == 'orders':
                command = lambda: add_order()
            else:
                command = lambda: add_record(table_name, child)
            add_button = Button(child, text=f"Додати {edit_table_name}", bg="#404040", fg="#fff",
                                font=("Arial", 13, 'bold'),
                                command=command)
            delete_button = Button(child, text=f"Видалити {edit_table_name}", bg="#404040", fg="#fff",
                                   font=("Arial", 13, 'bold'),
                                   command=lambda: delete_record(table_name, child))
            add_button.grid(row=2, column=0, padx=5, pady=10, sticky="ew")
            delete_button.grid(row=2, column=1, padx=5, pady=10, sticky="ew")
        child.grid_rowconfigure(1, weight=1)
        child.grid_columnconfigure(0, weight=1)

    def bind_delete_key(tree, table_name):
        def delete_record(event):
            selected_item = tree.focus()
            if not selected_item:
                return

            row_data = tree.item(selected_item)['values']
            connect_delete(row_data, table_name)

            tree.delete(selected_item)

        tree.bind("<Delete>", delete_record)

    child, canvas = create_child_window(root, 750, 400, '#303030', translations.get(table, table).title())
    child.resizable(True, True)
    canvas.destroy()

    button = Button(child, text="⬅️", command=lambda: child.destroy(), bg="#404040", fg="#fff",
                    font=("Arial", 15, "bold"))
    button.grid(row=0, column=0, padx=5, pady=5, sticky="nw")
    open_database_and_display_table("dry_cleaning.db", table, child)
