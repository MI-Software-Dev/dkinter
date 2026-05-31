from dkinter import App, Label, Button, Text, PackLayout, PackLayoutItem, State, Ref, LiveText

char_count = State("Characters: 0")
text_ref: Ref[LiveText] = Ref(Text)

def on_change(value: str):
    char_count.set(f"Characters: {len(value)}")

def clear():
    text_ref.current.clear()

App(
    title="dkinter - Text widget demo",
    width=400,
    height=320,
    layout=PackLayout(items=[
        PackLayoutItem(widget=Text(ref=text_ref, on_change=on_change, width=40, height=10),
                       fill="both", expand=True, padx=10, pady=10),
        PackLayoutItem(widget=Label(text=char_count), pady=2),
        PackLayoutItem(widget=Button(text="Clear", on_click=clear), pady=8),
    ])
).run()
