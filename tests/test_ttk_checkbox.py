from dkinter import App, Label, Button, PackLayout, PackLayoutItem, State
from dkinter.widgets.ttk import Checkbutton

dark_mode = State(False)
status = State("Dark mode: OFF")


def on_change(checked: bool):
    status.set(f"Dark mode: {'ON' if checked else 'OFF'}")


App(
    title="dkinter - ttk Checkbutton demo",
    width=300,
    height=180,
    # theme="xpnative",
    layout=PackLayout(
        items=[
            PackLayoutItem(
                widget=Checkbutton(
                    text="Enable dark mode",
                    value=dark_mode,
                    font=("Arial", 11),
                    on_change=on_change,
                ),
                pady=20,
            ),
            PackLayoutItem(widget=Label(text=status), pady=4),
            PackLayoutItem(
                widget=Button(
                    text="Toggle via State",
                    on_click=lambda: dark_mode.set(not dark_mode.get()),
                ),
                pady=8,
            ),
        ]
    ),
).run()
