from __future__ import annotations
from typing import TYPE_CHECKING, Callable, Literal
from dkinter.widget import Widget

if TYPE_CHECKING:
    from dkinter.state import State
    from dkinter.ref import Ref
    from dkinter.menu import Menu


class Listbox(Widget):
    def __init__(
        self,
        items: list[str] | State[list[str]] | None = None,
        select_mode: Literal["single", "multiple", "extended"] = "single",
        height: int = 10,
        visible: bool | State[bool] = True,
        ref: Ref[Listbox] | None = None,
        context_menu: Menu | None = None,
        font: tuple | str | None = None,
        fg: str | None = None,
        bg: str | None = None,
        on_select: Callable[[list[str]], None] | None = None,
        on_click: Callable[[], None] | None = None,
        on_right_click: Callable[[], None] | None = None,
        on_double_click: Callable[[], None] | None = None,
        on_enter: Callable[[], None] | None = None,
        on_leave: Callable[[], None] | None = None,
        on_focus_in: Callable[[], None] | None = None,
        on_focus_out: Callable[[], None] | None = None,
        on_key: Callable[[str], None] | None = None,
    ) -> None:
        super().__init__(visible=visible, ref=ref, context_menu=context_menu,
                         font=font, fg=fg, bg=bg,
                         on_click=on_click, on_right_click=on_right_click,
                         on_double_click=on_double_click, on_enter=on_enter,
                         on_leave=on_leave, on_focus_in=on_focus_in,
                         on_focus_out=on_focus_out, on_key=on_key)
        self.items = items if items is not None else []
        self.select_mode = select_mode
        self.height = height
        self.on_select = on_select
