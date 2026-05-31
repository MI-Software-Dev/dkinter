from __future__ import annotations
import tkinter as tk
import tkinter.ttk as ttk
from typing import Callable

from dkinter.layouts.PackLayout import PackLayout
from dkinter.layouts.GridLayout import GridLayout
from dkinter.layouts.PlaceLayout import PlaceLayout
from dkinter.menu import MenuBar, Menu
from dkinter.widgets.tk._builder import _build_layout, _populate_menu


class App:
    def __init__(
        self,
        title: str = "App",
        width: int = 800,
        height: int = 600,
        resizable: bool = True,
        theme: str | None = None,
        layout: PackLayout | GridLayout | PlaceLayout | None = None,
        menu: MenuBar | None = None,
        on_close: Callable[[], None] | None = None,
        on_key: Callable[[str], None] | None = None,
        on_resize: Callable[[int, int], None] | None = None,
        on_focus_in: Callable[[], None] | None = None,
        on_focus_out: Callable[[], None] | None = None,
    ) -> None:
        self.title = title
        self.width = width
        self.height = height
        self.resizable = resizable
        self.theme = theme
        self.layout = layout
        self.menu = menu
        self.on_close = on_close
        self.on_key = on_key
        self.on_resize = on_resize
        self.on_focus_in = on_focus_in
        self.on_focus_out = on_focus_out

    def run(self) -> None:
        root = tk.Tk()
        root.title(self.title)
        if self.theme:
            ttk.Style().theme_use(self.theme)
        root.geometry(f"{self.width}x{self.height}")
        root.resizable(self.resizable, self.resizable)
        if self.on_close:
            root.protocol("WM_DELETE_WINDOW", self.on_close)
        if self.on_key:
            root.bind("<Key>", lambda e: self.on_key(e.char))
        if self.on_resize:
            root.bind(
                "<Configure>",
                lambda e: self.on_resize(e.width, e.height) if e.widget is root else None,
            )
        if self.on_focus_in:
            root.bind("<FocusIn>", lambda _: self.on_focus_in())
        if self.on_focus_out:
            root.bind("<FocusOut>", lambda _: self.on_focus_out())
        if self.menu:
            menubar = tk.Menu(root, tearoff=0)
            for menu in self.menu.menus:
                dropdown = tk.Menu(menubar, tearoff=0)
                _populate_menu(dropdown, menu)
                menubar.add_cascade(label=menu.label, menu=dropdown)
            root.config(menu=menubar)
        _build_layout(root, self.layout)
        root.mainloop()
