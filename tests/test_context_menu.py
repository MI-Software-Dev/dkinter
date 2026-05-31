from dkinter import (App, Label, Entry, Button,
                     PackLayout, PackLayoutItem,
                     Menu, MenuCommand, MenuSeparator,
                     State, Ref, LiveEntry)

status = State("Right-click the label or entry")
entry_ref: Ref[LiveEntry] = Ref(Entry)

App(
    title="dkinter - Context menu demo",
    width=360,
    height=180,
    layout=PackLayout(items=[
        PackLayoutItem(
            widget=Label(
                text="Right-click me",
                context_menu=Menu(items=[
                    MenuCommand(label="Say Hello", on_click=lambda: status.set("Hello!")),
                    MenuSeparator(),
                    MenuCommand(label="Say Bye",   on_click=lambda: status.set("Bye!")),
                ]),
            ),
            pady=16,
        ),
        PackLayoutItem(
            widget=Entry(
                ref=entry_ref,
                context_menu=Menu(items=[
                    MenuCommand(label="Clear", on_click=lambda: entry_ref.current.clear()),
                ]),
            ),
            fill="x", padx=20, pady=4,
        ),
        PackLayoutItem(widget=Label(text=status), pady=12),
    ])
).run()
