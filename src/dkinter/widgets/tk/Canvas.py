from __future__ import annotations
from typing import TYPE_CHECKING, Callable
from dkinter.widget import Widget

if TYPE_CHECKING:
    from dkinter.state import State
    from dkinter.ref import Ref
    from dkinter.menu import Menu


class Canvas(Widget):
    def __init__(
        self,
        width: int = 400,
        height: int = 300,
        visible: bool | State[bool] = True,
        ref: Ref[Canvas] | None = None,
        context_menu: Menu | None = None,
        font: tuple | str | None = None,
        fg: str | None = None,
        bg: str | None = None,
        on_click: Callable[[int, int], None] | None = None,
        on_right_click: Callable[[int, int], None] | None = None,
        on_double_click: Callable[[int, int], None] | None = None,
        on_mouse_move: Callable[[int, int], None] | None = None,
        on_mouse_release: Callable[[int, int], None] | None = None,
        on_enter: Callable[[], None] | None = None,
        on_leave: Callable[[], None] | None = None,
        on_key: Callable[[str], None] | None = None,
    ) -> None:
        super().__init__(visible=visible, ref=ref, context_menu=context_menu,
                         font=font, fg=fg, bg=bg,
                         on_click=on_click, on_right_click=on_right_click,
                         on_double_click=on_double_click,
                         on_enter=on_enter, on_leave=on_leave, on_key=on_key)
        self.width = width
        self.height = height
        self.bg = bg
        self.on_mouse_move = on_mouse_move
        self.on_mouse_release = on_mouse_release
