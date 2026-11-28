# Dry Cleaning Management

A desktop app for running a dry cleaner: clients, orders, services and staff in a local SQLite database, with reports and search.

## Features

- Login and registration. Passwords are stored as salted PBKDF2-SHA256 hashes.
- Tables for clients, orders, order details, services and employees: add, edit and delete records.
- New orders with a choice of services and an automatic total price.
- The database is created on the first run. SQLite triggers keep the report tables in sync with the main tables.
- Reports on orders, services and employee workload, with live search and filtering.
- Tkinter interface with hover animation on the menu buttons.

## Tech stack

- Python 3.10+
- Tkinter: interface
- SQLite3: database

Standard library only, no third-party dependencies.

## Project structure

```text
Dry-Cleaning-Management/
├── main.py              Main menu
└── modules/
    ├── animation.py     Button hover animation
    ├── create_root.py   Window helpers
    ├── database.py      Tables and triggers
    ├── login.py         Login and registration
    ├── read_table.py    Table view and editing, new orders
    └── search_table.py  Reports with search
```

## How it was made

I wrote it myself. AI only helped with small things.
