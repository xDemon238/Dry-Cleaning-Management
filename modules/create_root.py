from tkinter import Tk, Canvas, Toplevel


def create_root(width, height, bg, title=''):
    root = Tk()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    root.resizable(False, False)
    root.geometry(f'+{x}+{y}')
    root.config(bg=bg)
    root.title(title)

    canvas = Canvas(root, bg=bg, highlightthickness=0, width=width, height=height)
    canvas.pack()
    return root, canvas


def create_child_window(root, width, height, bg, title):
    child = Toplevel(root)
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    child.geometry(f'{width}x{height}+{x}+{y}')
    child.resizable(False, False)
    child.config(bg=bg)
    child.title(title)

    canvas = Canvas(child, bg=bg, highlightthickness=0, width=width, height=height)
    canvas.pack(fill='both', expand=True)
    return child, canvas
