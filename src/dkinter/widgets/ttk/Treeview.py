from __future__ import annotations
from typing import TYPE_CHECKING, Callable, Literal
from dkinter.widget import Widget

if TYPE_CHECKING:
    from dkinter.state import State
    from dkinter.ref import Ref
    from dkinter.menu import Menu


class Treeview(Widget):
    def __init__(
        self,
        columns: list[str] | None = None,
        rows: list[list[str]] | State[list[list[str]]] | None = None,
        show: Literal["headings", "tree", "tree headings"] = "headings",
        height: int = 10,
        visible: bool | State[bool] = True,
        ref: Ref[Treeview] | None = None,
        context_menu: Menu | None = None,
        font: tuple | str | None = None,
        fg: str | None = None,
        bg: str | None = None,
        on_select: Callable[[list[list[str]]], None] | None = None,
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
        self.columns = columns or []
        self.rows = rows if rows is not None else []
        self.show = show
        self.height = height
        self.on_select = on_select
