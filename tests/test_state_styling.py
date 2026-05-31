from dkinter import (App, Label, Button, Frame, State,
                     PackLayout, PackLayoutItem, GridLayout, GridLayoutItem)
from dkinter.widgets.ttk import Label as TtkLabel, Button as TtkButton

color = State("#cc0000")
font  = State(("Arial", 11))
bg    = State("#0055cc")

def toggle():
    if color.get() == "#cc0000":
        color.set("#0055cc")
        font.set(("Arial", 14, "bold"))
        bg.set("#cc0000")
    else:
        color.set("#cc0000")
        font.set(("Arial", 11))
        bg.set("#0055cc")

App(
    title="dkinter - State styling",
    width=380,
    height=240,
    theme="clam",
    layout=PackLayout(items=[
        PackLayoutItem(
            widget=Label(text="tk widgets", font=("Arial", 10, "bold")),
            pady=(12, 4),
        ),
        PackLayoutItem(
            widget=Frame(
                layout=GridLayout(
                    column_weights={0: 1, 1: 1},
                    items=[
                        GridLayoutItem(
                            widget=Label(text="Reactive label", fg=color, font=font),
                            row=0, column=0, pady=4,
                        ),
                        GridLayoutItem(
                            widget=Button(text="Reactive button", bg=bg, fg=State("white"), font=font),
                            row=0, column=1, pady=4, padx=8,
                        ),
                    ],
                ),
            ),
            fill="x", padx=16,
        ),
        PackLayoutItem(
            widget=Label(text="ttk widgets", font=("Arial", 10, "bold")),
            pady=(12, 4),
        ),
        PackLayoutItem(
            widget=Frame(
                layout=GridLayout(
                    column_weights={0: 1, 1: 1},
                    items=[
                        GridLayoutItem(
                            widget=TtkLabel(text="Reactive label", fg=color, font=font),
                            row=0, column=0, pady=4,
                        ),
                        GridLayoutItem(
                            widget=TtkButton(text="Reactive button", fg=bg, font=font),
                            row=0, column=1, pady=4, padx=8,
                        ),
                    ],
                ),
            ),
            fill="x", padx=16,
        ),
        PackLayoutItem(
            widget=Button(text="Toggle styles", on_click=toggle, font=("Arial", 10, "bold")),
            pady=16,
        ),
    ])
).run()
