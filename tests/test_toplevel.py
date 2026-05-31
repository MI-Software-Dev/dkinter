from dkinter import (
    App,
    Toplevel,
    Label,
    Button,
    Entry,
    State,
    PackLayout,
    PackLayoutItem,
)

name = State("")
result = State("(none)")

info_dialog = Toplevel(
    title="Info",
    width=300,
    height=120,
    modal=True,
    layout=PackLayout(
        items=[
            PackLayoutItem(
                widget=Label(text="This is a modal dialog.", font=("Arial", 10)),
                pady=20,
            ),
            PackLayoutItem(
                widget=Button(text="Close", on_click=lambda: info_dialog.close()),
                pady=4,
            ),
        ]
    ),
)

input_dialog = Toplevel(
    title="Enter your name",
    width=320,
    height=140,
    modal=True,
    on_close=lambda: result.set("(cancelled)"),
    layout=PackLayout(
        items=[
            PackLayoutItem(
                widget=Label(text="Name:", font=("Arial", 10)),
                anchor="w",
                padx=20,
                pady=(16, 4),
            ),
            PackLayoutItem(
                widget=Entry(on_change=name.set, font=("Arial", 11)), fill="x", padx=20
            ),
            PackLayoutItem(
                widget=Button(
                    text="OK",
                    on_click=lambda: (
                        result.set(f"Hello, {name.get()}!"),
                        input_dialog.close(),
                    ),
                ),
                pady=12,
            ),
        ]
    ),
)

App(
    title="dkinter - Toplevel",
    width=340,
    height=220,
    layout=PackLayout(
        items=[
            PackLayoutItem(
                widget=Label(text="Toplevel demo", font=("Arial", 12, "bold")),
                pady=(20, 12),
            ),
            PackLayoutItem(
                widget=Button(text="Open modal info", on_click=info_dialog.open),
                pady=4,
            ),
            PackLayoutItem(
                widget=Button(text="Open input dialog", on_click=input_dialog.open),
                pady=4,
            ),
            PackLayoutItem(
                widget=Label(text=result, font=("Arial", 10), fg="#005500"),
                pady=12,
            ),
        ]
    ),
).run()
