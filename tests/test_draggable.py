from dkinter import (App, Canvas, Label, Button,
                     PackLayout, PackLayoutItem,
                     State, Ref, LiveCanvas)

canvas_ref: Ref[LiveCanvas] = Ref(Canvas)
status = State("Click 'Draw shapes' to start")
initialized = False

def draw_shapes():
    global initialized
    if initialized:
        return
    initialized = True
    c = canvas_ref.current

    rect = c.draw_rect(40, 40, 120, 80, fill="lightblue", outline="steelblue")
    c.draw_text(75, 72, "Rect", fill="steelblue")
    c.make_draggable(rect)
    c.make_hoverable(rect,
                     hover={"fill": "steelblue", "outline": "navy", "width": 3},
                     normal={"fill": "lightblue", "outline": "steelblue", "width": 1})

    oval = c.draw_oval(220, 50, 110, 90, fill="lightyellow", outline="orange")
    c.draw_text(260, 88, "Oval", fill="orange")
    c.make_draggable(oval)
    c.make_hoverable(oval,
                     hover={"fill": "orange", "outline": "darkorange", "width": 3},
                     normal={"fill": "lightyellow", "outline": "orange", "width": 1})

    tri = c.draw_polygon([(180, 210), (280, 210), (230, 140)],
                         fill="lightgreen", outline="green")
    c.make_draggable(tri)
    c.make_hoverable(tri,
                     hover={"fill": "green", "outline": "darkgreen", "width": 3},
                     normal={"fill": "lightgreen", "outline": "green", "width": 1})

    status.set("Hover to highlight — drag to move")

App(
    title="dkinter - Hover & Drag",
    width=420,
    height=320,
    layout=PackLayout(items=[
        PackLayoutItem(
            widget=Canvas(bg="white", ref=canvas_ref),
            fill="both", expand=True, padx=8, pady=8,
        ),
        PackLayoutItem(widget=Label(text=status), pady=2),
        PackLayoutItem(widget=Button(text="Draw shapes", on_click=draw_shapes), pady=6),
    ])
).run()
