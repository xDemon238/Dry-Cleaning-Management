from tkinter import Label, NW, Button
from modules.create_root import create_root
from modules.login import authorization
from modules.database import initialize_database
from modules.read_table import read_table
from modules.search_table import search_table
from modules import animation


def create_button(root, text, font, bg, fg, activebackground, activeforeground, command):
    return Button(root, text=text, font=font, bg=bg, fg=fg, activebackground=activebackground,
                  activeforeground=activeforeground, command=command)


def bind_button_events(button, canvas, button_window):
    button.bind("<Enter>", lambda event: animation.on_enter(event, button, canvas, button_window))
    button.bind("<Leave>", lambda event: animation.on_leave(event, button, canvas, button_window))


def bind_more_button_events(button):
    button.bind("<Enter>", lambda event: button.config(fg='#fff'))
    button.bind("<Leave>", lambda event: button.config(fg='#E8E8E8'))


authorization()
initialize_database()
root, canvas = create_root(537, 420, '#303030', 'Головна')
button_font = ('Arial', 15)
button_bg = '#727272'
button_fg = '#E8E8E8'
button_activebg = '#606060'
button_activefg = '#E8E8E8'

title_label = Label(root, text='Dry Cleaning', font=('Arial', 21, 'bold'), bg='#303030', fg='#fff')

orders_button = create_button(root, 'Замовлення', button_font, button_bg, button_fg, button_activebg, button_activefg,
                              lambda: read_table(root, 'orders'))
services_button = create_button(root, 'Послуги', button_font, button_bg, button_fg, button_activebg, button_activefg,
                                lambda: read_table(root, 'services'))
workers_button = create_button(root, 'Працівники', button_font, button_bg, button_fg, button_activebg, button_activefg,
                               lambda: read_table(root, 'workers'))
clients_button = create_button(root, 'Клієнти', button_font, button_bg, button_fg, button_activebg, button_activefg,
                               lambda: read_table(root, 'clients'))
details_button = create_button(root, 'Деталі', button_font, button_bg, button_fg, button_activebg, button_activefg,
                               lambda: read_table(root, 'details'))

more_orders_button = create_button(root, 'Звіт по\nзамовленням', button_font, button_bg, button_fg, button_activebg,
                                   button_activefg, lambda: search_table(root, 'orders_info'))
more_services_button = create_button(root, 'Звіт по\nпослугам', button_font, button_bg, button_fg, button_activebg,
                                     button_activefg, lambda: search_table(root, 'services_info'))
more_workers_button = create_button(root, 'Звіт по\nпрацівникам', button_font, button_bg, button_fg, button_activebg,
                                    button_activefg, lambda: search_table(root, 'workers_info'))

canvas.create_window(31, 18, width=475, height=72, anchor=NW, window=title_label)
orders_window = canvas.create_window(-3, 134, width=190, height=50, anchor=NW, window=orders_button)
services_window = canvas.create_window(-3, 189, width=190, height=50, anchor=NW, window=services_button)
workers_window = canvas.create_window(-3, 244, width=190, height=50, anchor=NW, window=workers_button)
clients_window = canvas.create_window(-3, 299, width=190, height=50, anchor=NW, window=clients_button)
details_window = canvas.create_window(-3, 354, width=190, height=50, anchor=NW, window=details_button)

more_orders_window = canvas.create_window(326, 154, width=192, height=59, anchor=NW, window=more_orders_button)
more_services_window = canvas.create_window(326, 237, width=192, height=59, anchor=NW, window=more_services_button)
more_workers_window = canvas.create_window(326, 320, width=192, height=59, anchor=NW, window=more_workers_button)

for i in [[orders_button, orders_window], [services_button, services_window], [workers_button, workers_window], [
    clients_button, clients_window], [details_button, details_window]]:
    bind_button_events(i[0], canvas, i[1])

bind_more_button_events(more_orders_button)
bind_more_button_events(more_services_button)
bind_more_button_events(more_workers_button)

root.mainloop()
