from dkinter import (App, Label, Button, Combobox, Progressbar, Notebook, Tab,
                     PackLayout, PackLayoutItem, GridLayout, GridLayoutItem,
                     State, Ref, LiveProgressbar)

progress = State(0.0)
status = State("Select a language and click Load")
bar_ref: Ref[LiveProgressbar] = Ref(Progressbar)

def on_language_select(value: str):
    status.set(f"Selected: {value}")

def simulate_load():
    progress.set(0.0)
    status.set("Loading...")

    def step(n):
        if n <= 100:
            progress.set(float(n))
            bar_ref.current._widget.after(30, lambda: step(n + 10))
        else:
            status.set("Done!")

    step(0)

App(
    title="dkinter - ttk demo",
    width=420,
    height=320,
    layout=PackLayout(items=[
        PackLayoutItem(
            widget=Notebook(tabs=[
                Tab(title="Combobox", layout=PackLayout(items=[
                    PackLayoutItem(
                        widget=Combobox(
                            values=["Python", "Rust", "Go", "TypeScript"],
                            on_select=on_language_select,
                        ),
                        fill="x", padx=20, pady=20,
                    ),
                    PackLayoutItem(widget=Label(text=status), pady=4),
                    PackLayoutItem(widget=Button(text="Load", on_click=simulate_load), pady=10),
                ])),
                Tab(title="Progressbar", layout=PackLayout(items=[
                    PackLayoutItem(
                        widget=Progressbar(value=progress, maximum=100.0, ref=bar_ref),
                        fill="x", padx=20, pady=30,
                    ),
                    PackLayoutItem(widget=Label(text=status), pady=4),
                    PackLayoutItem(widget=Button(text="Simulate", on_click=simulate_load), pady=10),
                ])),
            ]),
            fill="both", expand=True,
        ),
    ])
).run()
