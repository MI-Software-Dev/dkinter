from dkinter import (App, Label, Button, Entry, Frame, Checkbutton,
                     PackLayout, PackLayoutItem)

App(
    title="dkinter - Styling demo",
    width=360,
    height=280,
    theme="clam",
    layout=PackLayout(items=[
        PackLayoutItem(
            widget=Label(
                text="dkinter Styling",
                font=("Arial", 18, "bold"),
                fg="#ffffff",
                bg="#2b2b2b",
            ),
            fill="x", pady=0,
        ),
        PackLayoutItem(
            widget=Frame(
                bg="#2b2b2b",
                layout=PackLayout(items=[
                    PackLayoutItem(
                        widget=Label(text="Username:", fg="#cccccc", bg="#2b2b2b",
                                     font=("Arial", 10)),
                        anchor="w", padx=20, pady=(10, 2),
                    ),
                    PackLayoutItem(
                        widget=Entry(bg="#3c3c3c", fg="#ffffff", font=("Arial", 11)),
                        fill="x", padx=20, pady=(0, 8),
                    ),
                    PackLayoutItem(
                        widget=Checkbutton(text="Remember me", fg="#cccccc",
                                           bg="#2b2b2b", font=("Arial", 10)),
                        padx=20, pady=4,
                    ),
                    PackLayoutItem(
                        widget=Button(text="Sign In", bg="#0078d4", fg="#ffffff",
                                      font=("Arial", 11, "bold")),
                        pady=12,
                    ),
                ]),
            ),
            fill="both", expand=True,
        ),
    ])
).run()
