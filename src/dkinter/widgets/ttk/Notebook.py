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


class Tab:
    def __init__(
        self,
        title: str,
        layout: PackLayout | GridLayout | PlaceLayout,
    ) -> None:
        self.title = title
        self.layout = layout


class Notebook(Widget):
    def __init__(
        self,
        tabs: list[Tab] | None = None,
        visible: bool | State[bool] = True,
        ref: Ref[Notebook] | None = None,
        context_menu: Menu | None = None,
        on_change: Callable[[int], None] | None = None,
    ) -> None:
        super().__init__(visible=visible, ref=ref, context_menu=context_menu)
        self.tabs = tabs or []
        self.on_change = on_change
