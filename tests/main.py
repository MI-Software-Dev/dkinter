from dkinter import App, Label, PackLayout, PackLayoutItem, State

size_text = State("Resize the window...")

app = App(
    title="dkinter - App events demo",
    width=320,
    height=160,
    on_key=lambda key: size_text.set(f"Key pressed: {repr(key)}"),
    on_resize=lambda w, h: size_text.set(f"Window: {w} x {h}"),
    layout=PackLayout(items=[
        PackLayoutItem(widget=Label(text=size_text), pady=20),
        PackLayoutItem(widget=Label(text="(press a key or resize)"), pady=5),
    ])
)
app.run()
