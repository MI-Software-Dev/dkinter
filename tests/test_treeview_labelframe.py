from dkinter import App, Label, Treeview, LabelFrame, PackLayout, PackLayoutItem, State

selected_text = State("(nothing selected)")

App(
    title="dkinter - Treeview & LabelFrame demo",
    width=420,
    height=320,
    layout=PackLayout(
        items=[
            PackLayoutItem(
                widget=LabelFrame(
                    text="People",
                    layout=PackLayout(
                        items=[
                            PackLayoutItem(
                                widget=Treeview(
                                    columns=["Name", "Age", "City"],
                                    rows=[
                                        ["Alice", "30", "Bangkok"],
                                        ["Bob", "25", "London"],
                                        ["Carol", "35", "New York"],
                                        ["Dave", "28", "Tokyo"],
                                    ],
                                    height=6,
                                    on_select=lambda rows: selected_text.set(
                                        f"Selected: {rows[0][0]}" if rows else "(none)"
                                    ),
                                ),
                                fill="both",
                                expand=True,
                                padx=4,
                                pady=4,
                            ),
                        ]
                    ),
                ),
                fill="both",
                expand=True,
                padx=10,
                pady=10,
            ),
            PackLayoutItem(widget=Label(text=selected_text), pady=6),
        ]
    ),
).run()
