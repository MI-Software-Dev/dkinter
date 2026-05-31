from dkinter import (App, Label, Checkbutton, Radiobutton,
                     PackLayout, PackLayoutItem)

App(
    title="dkinter - Checkbox color demo",
    width=280,
    height=260,
    layout=PackLayout(items=[
        PackLayoutItem(widget=Label(text="Colored checkboxes:",
                                    font=("Arial", 10, "bold")), pady=(12, 4)),
        PackLayoutItem(widget=Checkbutton(text="Red indicator",
                                          fg="#cc0000", check_bg="#ff4444"), pady=4),
        PackLayoutItem(widget=Checkbutton(text="Green indicator",
                                          fg="#007700", check_bg="#44cc44"), pady=4),
        PackLayoutItem(widget=Checkbutton(text="Blue indicator",
                                          fg="#0055cc", check_bg="#4488ff"), pady=4),
        PackLayoutItem(widget=Label(text="Colored radio buttons:",
                                    font=("Arial", 10, "bold")), pady=(12, 4)),
        PackLayoutItem(widget=Radiobutton(text="Option A", value="a",
                                           fg="#cc6600", check_bg="#ffaa33"), pady=4),
        PackLayoutItem(widget=Radiobutton(text="Option B", value="b",
                                           fg="#6600cc", check_bg="#aa44ff"), pady=4),
    ])
).run()
