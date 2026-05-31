from __future__ import annotations
from typing import TYPE_CHECKING, Callable

if TYPE_CHECKING:
    from dkinter.state import State
    from dkinter.ref import Ref
    from dkinter.menu import Menu


class Widget:
    def __init__(
        self,
        visible: bool | State[bool] = True,
        ref: Ref | None = None,
        context_menu: Menu | None = None,
        font: tuple | str | State | None = None,
        fg: str | State[str] | None = None,
        bg: str | State[str] | None = None,
        on_click: Callable[[], None] | None = None,
        on_right_click: Callable[[], None] | None = None,
        on_double_click: Callable[[], None] | None = None,
        on_enter: Callable[[], None] | None = None,
        on_leave: Callable[[], None] | None = None,
        on_focus_in: Callable[[], None] | None = None,
        on_focus_out: Callable[[], None] | None = None,
        on_key: Callable[[str], None] | None = None,
    ) -> None:
        self.visible = visible
        self.ref = ref
        self.context_menu = context_menu
        self.font = font
        self.fg = fg
        self.bg = bg
        self.on_click = on_click
        self.on_right_click = on_right_click
        self.on_double_click = on_double_click
        self.on_enter = on_enter
        self.on_leave = on_leave
        self.on_focus_in = on_focus_in
        self.on_focus_out = on_focus_out
        self.on_key = on_key
