from dkinter import (
    App,
    Canvas,
    Label,
    Button,
    GridLayout,
    GridLayoutItem,
    State,
    Ref,
    LiveCanvas,
)

canvas_ref: Ref[LiveCanvas] = Ref(Canvas)
status = State("Click and drag to draw")
drawing = False
last_pos: tuple[int, int] | None = None


def on_press(x: int, y: int):
    global drawing, last_pos
    drawing = True
    last_pos = (x, y)


def on_move(x: int, y: int):
    global last_pos
    if drawing and last_pos:
        canvas_ref.current.draw_line(
            last_pos[0], last_pos[1], x, y, fill="black", width=2
        )
        last_pos = (x, y)
        status.set(f"Drawing at ({x}, {y})")


def on_release(x: int, y: int):
    global drawing, last_pos
    drawing = False
    last_pos = None
    status.set("Click and drag to draw")


def clear():
    canvas_ref.current.clear()


def draw_demo():
    c = canvas_ref.current
    c.clear()
    c.draw_rect(20, 20, 80, 60, fill="lightblue", outline="blue")
    c.draw_oval(130, 20, 80, 60, fill="lightyellow", outline="orange")
    c.draw_line(20, 120, 200, 120, fill="red", width=3)
    c.draw_text(20, 140, "Hello dkinter Canvas!", fill="purple")
    c.draw_polygon(
        [(230, 30), (290, 30), (260, 90)], fill="lightgreen", outline="green"
    )


App(
    title="dkinter - Canvas demo",
    width=480,
    height=360,
    layout=GridLayout(
        column_weights={0: 1, 1: 1},
        row_weights={0: 1},
        items=[
            GridLayoutItem(
                widget=Canvas(
                    bg="white",
                    ref=canvas_ref,
                    on_click=on_press,
                    on_mouse_move=on_move,
                    on_mouse_release=on_release,
                ),
                row=0,
                column=0,
                columnspan=2,
                sticky="nsew",
                padx=10,
                pady=10,
            ),
            GridLayoutItem(
                widget=Label(text=status), row=1, column=0, columnspan=2, pady=2
            ),
            GridLayoutItem(
                widget=Button(text="Clear", on_click=clear),
                row=2,
                column=0,
                padx=10,
                pady=6,
            ),
            GridLayoutItem(
                widget=Button(text="Demo shapes", on_click=draw_demo),
                row=2,
                column=1,
                padx=10,
                pady=6,
            ),
        ],
    ),
).run()
