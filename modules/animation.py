active_animations = {}


def on_enter(event, button, canvas, button_window):
    if button in active_animations and active_animations[button] == True:
        return
    animate_button(button, 210, canvas, button_window, True)
    button.config(fg='#fff')


def on_leave(event, button, canvas, button_window):
    if button in active_animations and active_animations[button] == True:
        active_animations[button] = False
    animate_button(button, 190, canvas, button_window, False)
    button.config(fg='#E8E8E8')


def animate_button(button, end_width, canvas, button_window, is_expanding):
    current_width = float(canvas.itemcget(button_window, "width"))

    if button in active_animations and active_animations[button] != is_expanding:
        is_expanding = False

    if (is_expanding and current_width >= end_width) or (not is_expanding and current_width <= end_width):
        if button in active_animations:
            del active_animations[button]
        return

    if button in active_animations and active_animations[button] != is_expanding:
        return

    active_animations[button] = is_expanding
    step = 1 if is_expanding else -1
    new_width = current_width + step
    canvas.itemconfig(button_window, width=new_width)
    button.after(10, lambda: animate_button(button, end_width, canvas, button_window, is_expanding))
