from dkinter import (App, Label, Button, Listbox, Spinner,
                     GridLayout, GridLayoutItem, PackLayout, PackLayoutItem,
                     State, Ref, LiveListbox, LiveSpinner)

selected_text = State("(nothing selected)")
listbox_ref = Ref(Listbox)
spinner_ref: Ref[LiveSpinner] = Ref(Spinner)

def on_select(items: list[str]):
    selected_text.set(f"Selected: {', '.join(items)}")

App(
    title="dkinter - Listbox & Spinner demo",
    width=360,
    height=300,
    layout=PackLayout(items=[
        PackLayoutItem(
            widget=Listbox(
                items=["Apple", "Banana", "Cherry", "Date", "Elderberry"],
                select_mode="multiple",
                height=6,
                ref=listbox_ref,
                on_select=on_select,
            ),
            fill="x", padx=20, pady=10,
        ),
        PackLayoutItem(
            widget=Label(text=selected_text),
            pady=4,
        ),
        PackLayoutItem(
            widget=Spinner(
                values=["Option A", "Option B", "Option C"],
                wrap=True,
                ref=spinner_ref,
                on_change=lambda v: selected_text.set(f"Spinner: {v}"),
            ),
            fill="x", padx=20, pady=10,
        ),
    ])
).run()
