from dkinter import (
    App,
    Label,
    Button,
    Canvas,
    GridLayout,
    GridLayoutItem,
    State,
    Ref,
    LiveCanvas,
    open_file,
    save_file,
    open_directory,
    show_info,
    show_warning,
    show_error,
    ask_yes_no,
    pick_color,
)

status = State("Use the buttons below")
canvas_ref: Ref[LiveCanvas] = Ref(Canvas)
fill_color = State("#4a90d9")


def do_open():
    path = open_file(
        title="Open a file", filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    status.set(f"Opened: {path}" if path else "Cancelled")


def do_save():
    path = save_file(
        title="Save as", default_extension=".txt", filetypes=[("Text files", "*.txt")]
    )
    status.set(f"Save to: {path}" if path else "Cancelled")


def do_color():
    color = pick_color(title="Pick fill color", initial=fill_color.get())
    if color:
        fill_color.set(color)
        status.set(f"Color: {color}")
        c = canvas_ref.current
        c.clear()
        c.draw_rect(20, 20, 160, 100, fill=color, outline="black")
        c.draw_oval(200, 20, 120, 100, fill=color, outline="black")


def do_confirm():
    if ask_yes_no("Confirm", "Reset the canvas?"):
        canvas_ref.current.clear()
        status.set("Canvas cleared")
    else:
        status.set("Cancelled")


App(
    title="dkinter - Dialogs demo",
    width=440,
    height=340,
    layout=GridLayout(
        column_weights={0: 1, 1: 1, 2: 1, 3: 1},
        row_weights={0: 1},
        items=[
            GridLayoutItem(
                widget=Canvas(bg="white", ref=canvas_ref),
                row=0,
                column=0,
                columnspan=4,
                sticky="nsew",
                padx=8,
                pady=8,
            ),
            GridLayoutItem(
                widget=Label(text=status), row=1, column=0, columnspan=4, pady=4
            ),
            GridLayoutItem(
                widget=Button(text="Open", on_click=do_open),
                row=2,
                column=0,
                padx=4,
                pady=6,
            ),
            GridLayoutItem(
                widget=Button(text="Save", on_click=do_save),
                row=2,
                column=1,
                padx=4,
                pady=6,
            ),
            GridLayoutItem(
                widget=Button(text="Color", on_click=do_color),
                row=2,
                column=2,
                padx=4,
                pady=6,
            ),
            GridLayoutItem(
                widget=Button(text="Confirm", on_click=do_confirm),
                row=2,
                column=3,
                padx=4,
                pady=6,
            ),
        ],
    ),
).run()
