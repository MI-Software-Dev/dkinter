from __future__ import annotations
import tkinter as tk
import tkinter.ttk as ttk
from typing import Callable

from dkinter.layouts.PackLayout import PackLayout
from dkinter.layouts.GridLayout import GridLayout
from dkinter.layouts.PlaceLayout import PlaceLayout


class Toplevel:
    def __init__(
        self,
        title: str = "Window",
        width: int = 400,
        height: int = 300,
        resizable: bool = True,
        modal: bool = False,
        theme: str | None = None,
        layout: PackLayout | GridLayout | PlaceLayout | None = None,
        on_close: Callable[[], None] | None = None,
        on_key: Callable[[str], None] | None = None,
    ) -> None:
        self.title = title
        self.width = width
        self.height = height
        self.resizable = resizable
        self.modal = modal
        self.theme = theme
        self.layout = layout
        self.on_close = on_close
        self.on_key = on_key
        self._window: tk.Toplevel | None = None

    def open(self) -> None:
        if self._window and self._window.winfo_exists():
            self._window.lift()
            self._window.focus_set()
            return

        from dkinter.widgets.tk._builder import _build_layout

        win = tk.Toplevel()
        win.title(self.title)
        win.geometry(f"{self.width}x{self.height}")
        win.resizable(self.resizable, self.resizable)

        if self.theme:
            ttk.Style(win).theme_use(self.theme)

        def _on_close():
            self._window = None
            if self.on_close:
                self.on_close()
            win.destroy()

        win.protocol("WM_DELETE_WINDOW", _on_close)

        if self.on_key:
            win.bind("<Key>", lambda e: self.on_key(e.char))

        if self.layout:
            _build_layout(win, self.layout)

        if self.modal:
            win.grab_set()
            win.focus_set()

        self._window = win

    def close(self) -> None:
        if self._window and self._window.winfo_exists():
            self._window.destroy()
            self._window = None

    @property
    def is_open(self) -> bool:
        return self._window is not None and self._window.winfo_exists()
