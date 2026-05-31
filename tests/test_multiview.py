from dkinter import App, Label, Button, Entry, Frame, PackLayout, PackLayoutItem, State

current_view = State("home")


def go(view: str):
    current_view.set(view)


def home_view() -> Frame:
    return Frame(
        visible=State.derived(lambda: current_view.get() == "home"),
        layout=PackLayout(
            items=[
                PackLayoutItem(widget=Label(text="Home Screen"), pady=30),
                PackLayoutItem(
                    widget=Button(
                        text="Go to Settings", on_click=lambda: go("settings")
                    ),
                    pady=8,
                ),
                PackLayoutItem(
                    widget=Button(text="Go to About", on_click=lambda: go("about")),
                    pady=8,
                ),
            ]
        ),
    )


def settings_view() -> Frame:
    return Frame(
        visible=State.derived(lambda: current_view.get() == "settings"),
        layout=PackLayout(
            items=[
                PackLayoutItem(widget=Label(text="Settings Screen"), pady=30),
                PackLayoutItem(
                    widget=Entry(placeholder="Username"), fill="x", padx=40, pady=8
                ),
                PackLayoutItem(
                    widget=Button(text="Back", on_click=lambda: go("home")), pady=16
                ),
            ]
        ),
    )


def about_view() -> Frame:
    return Frame(
        visible=State.derived(lambda: current_view.get() == "about"),
        layout=PackLayout(
            items=[
                PackLayoutItem(widget=Label(text="About dkinter"), pady=20),
                PackLayoutItem(
                    widget=Label(text="A declarative UI library for Python"), pady=4
                ),
                PackLayoutItem(
                    widget=Button(text="Back", on_click=lambda: go("home")), pady=16
                ),
            ]
        ),
    )


App(
    title="dkinter - Multi-view demo",
    width=320,
    height=240,
    layout=PackLayout(
        items=[
            PackLayoutItem(widget=home_view(), fill="both", expand=True),
            PackLayoutItem(widget=settings_view(), fill="both", expand=True),
            PackLayoutItem(widget=about_view(), fill="both", expand=True),
        ]
    ),
).run()
