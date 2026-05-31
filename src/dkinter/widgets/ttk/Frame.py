from __future__ import annotations
from typing import TYPE_CHECKING, Callable
from dkinter.widget import Widget

if TYPE_CHECKING:
    from dkinter.state import State
    from dkinter.ref import Ref
    from dkinter.menu import Menu
    from dkinter.layouts.PackLayout import PackLayout
    from dkinter.layouts.GridLayout import GridLayout
    from dkinter.layouts.PlaceLayout import PlaceLayout


class Frame(Widget):
    def __init__(
        self,
        layout: PackLayout | GridLayout | PlaceLayout | None = None,
        visible: bool | State[bool] = True,
        ref: Ref[Frame] | None = None,
        context_menu: Menu | None = None,
        bg: str | None = None,
        padding: int | tuple | None = None,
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
                         bg=bg,
                         on_click=on_click, on_right_click=on_right_click,
                         on_double_click=on_double_click, on_enter=on_enter,
                         on_leave=on_leave, on_focus_in=on_focus_in,
                         on_focus_out=on_focus_out, on_key=on_key)
        self.layout = layout
        self.padding = padding
