from dkinter.widgets.ttk import Menubutton
from dkinter.menu import Menu, MenuCommand, MenuSeparator
from dkinter import (
    App,
    PackLayout,
    PackLayoutItem,
    GridLayout,
    GridLayoutItem,
    Frame,
    Label,
    State,
)

last_action = State("(none)")

App(
    title="dkinter - ttk Menubutton",
    width=360,
    height=200,
    theme="clam",
    layout=PackLayout(
        items=[
            PackLayoutItem(
                widget=Label(text="ttk Menubutton demo", font=("Arial", 12, "bold")),
                pady=(16, 8),
            ),
            PackLayoutItem(
                widget=Frame(
                    layout=GridLayout(
                        column_weights={0: 1, 1: 1, 2: 1},
                        items=[
                            GridLayoutItem(
                                widget=Menubutton(
                                    text="File",
                                    font=("Arial", 10),
                                    fg="#003399",
                                    menu=Menu(
                                        label="File",
                                        items=[
                                            MenuCommand(
                                                label="New",
                                                on_click=lambda: last_action.set("New"),
                                            ),
                                            MenuCommand(
                                                label="Open",
                                                on_click=lambda: last_action.set(
                                                    "Open"
                                                ),
                                            ),
                                            MenuSeparator(),
                                            MenuCommand(
                                                label="Exit",
                                                on_click=lambda: last_action.set(
                                                    "Exit"
                                                ),
                                            ),
                                        ],
                                    ),
                                ),
                                row=0,
                                column=0,
                                padx=6,
                            ),
                            GridLayoutItem(
                                widget=Menubutton(
                                    text="Edit",
                                    font=("Arial", 10),
                                    fg="#006600",
                                    menu=Menu(
                                        label="Edit",
                                        items=[
                                            MenuCommand(
                                                label="Cut",
                                                on_click=lambda: last_action.set("Cut"),
                                            ),
                                            MenuCommand(
                                                label="Copy",
                                                on_click=lambda: last_action.set(
                                                    "Copy"
                                                ),
                                            ),
                                            MenuCommand(
                                                label="Paste",
                                                on_click=lambda: last_action.set(
                                                    "Paste"
                                                ),
                                            ),
                                        ],
                                    ),
                                ),
                                row=0,
                                column=1,
                                padx=6,
                            ),
                            GridLayoutItem(
                                widget=Menubutton(
                                    text="View",
                                    font=("Arial", 10),
                                    bg="#ffe0cc",
                                    direction="above",
                                    menu=Menu(
                                        label="View",
                                        items=[
                                            MenuCommand(
                                                label="Zoom In",
                                                on_click=lambda: last_action.set(
                                                    "Zoom In"
                                                ),
                                            ),
                                            MenuCommand(
                                                label="Zoom Out",
                                                on_click=lambda: last_action.set(
                                                    "Zoom Out"
                                                ),
                                            ),
                                            MenuSeparator(),
                                            MenuCommand(
                                                label="Fullscreen",
                                                on_click=lambda: last_action.set(
                                                    "Fullscreen"
                                                ),
                                            ),
                                        ],
                                    ),
                                ),
                                row=0,
                                column=2,
                                padx=6,
                            ),
                        ],
                    ),
                ),
                fill="x",
                padx=20,
            ),
            PackLayoutItem(
                widget=Label(text=last_action, font=("Arial", 10), fg="#555555"),
                pady=(20, 0),
            ),
        ]
    ),
).run()
