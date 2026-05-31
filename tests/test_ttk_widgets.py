from dkinter.widgets.tk import Label, Button, Entry
from dkinter.widgets.ttk import (
    Label as TtkLabel,
    Button as TtkButton,
    Entry as TtkEntry,
)
from dkinter import App, GridLayout, GridLayoutItem, State

status = State("")

App(
    title="dkinter - tk vs ttk",
    width=380,
    height=260,
    theme="clam",
    layout=GridLayout(
        column_weights={0: 1, 1: 1},
        items=[
            GridLayoutItem(
                widget=Label(text="tk widgets", font=("Arial", 11, "bold")),
                row=0,
                column=0,
                pady=(12, 4),
            ),
            GridLayoutItem(
                widget=TtkLabel(text="ttk widgets", font=("Arial", 11, "bold")),
                row=0,
                column=1,
                pady=(12, 4),
            ),
            GridLayoutItem(
                widget=Label(text="A Label", fg="#cc0000", font=("Arial", 10)),
                row=1,
                column=0,
                pady=4,
            ),
            GridLayoutItem(
                widget=TtkLabel(text="A Label", fg="#cc0000", font=("Arial", 10)),
                row=1,
                column=1,
                pady=4,
            ),
            GridLayoutItem(
                widget=Button(
                    text="A Button",
                    bg="#0055cc",
                    fg="white",
                    font=("Arial", 10),
                    on_click=lambda: status.set("tk clicked"),
                ),
                row=2,
                column=0,
                pady=4,
            ),
            GridLayoutItem(
                widget=TtkButton(
                    text="A Button",
                    fg="#0055cc",
                    font=("Arial", 10),
                    on_click=lambda: status.set("ttk clicked"),
                ),
                row=2,
                column=1,
                pady=4,
            ),
            GridLayoutItem(
                widget=Entry(bg="#fffacd", fg="#555500", font=("Arial", 10)),
                row=3,
                column=0,
                padx=8,
                pady=4,
                sticky="ew",
            ),
            GridLayoutItem(
                widget=TtkEntry(fg="#005500", font=("Arial", 10)),
                row=3,
                column=1,
                padx=8,
                pady=4,
                sticky="ew",
            ),
            GridLayoutItem(
                widget=TtkEntry(bg="#fffacd", fg="#005500", font=("Arial", 10)),
                row=4,
                column=1,
                padx=8,
                pady=4,
                sticky="ew",
            ),
            GridLayoutItem(
                widget=Label(text=status), row=4, column=0, columnspan=2, pady=8
            ),
        ],
    ),
).run()
