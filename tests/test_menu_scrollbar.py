from dkinter import (App, Text, Label, Scrollbar,
                     MenuBar, Menu, MenuCommand, MenuSeparator,
                     GridLayout, GridLayoutItem, State, Ref, LiveText)

status = State("Ready")
text_ref: Ref[LiveText] = Ref(Text)

def new_doc():
    text_ref.current.clear()
    status.set("New document")

def save_doc():
    content = text_ref.current.value
    status.set(f"Saved ({len(content)} chars)")

App(
    title="dkinter - Menu & Scrollbar demo",
    width=480,
    height=340,
    menu=MenuBar(menus=[
        Menu(label="File", items=[
            MenuCommand(label="New",  on_click=new_doc),
            MenuCommand(label="Save", on_click=save_doc),
            MenuSeparator(),
            MenuCommand(label="Exit", on_click=lambda: None),
        ]),
        Menu(label="Edit", items=[
            MenuCommand(label="Clear", on_click=lambda: text_ref.current.clear()),
        ]),
    ]),
    layout=GridLayout(
        column_weights={0: 1, 1: 0},
        row_weights={0: 1, 1: 0},
        items=[
            GridLayoutItem(widget=Text(ref=text_ref, width=1, height=1),
                           row=0, column=0, sticky="nsew", padx=(6, 0), pady=6),
            GridLayoutItem(widget=Scrollbar(orient="vertical", target=text_ref),
                           row=0, column=1, sticky="ns", pady=6, padx=(0, 6)),
            GridLayoutItem(widget=Label(text=status),
                           row=1, column=0, columnspan=2, sticky="w", padx=6, pady=(0, 6)),
        ]
    )
).run()
