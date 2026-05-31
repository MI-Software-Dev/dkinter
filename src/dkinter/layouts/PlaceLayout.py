from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from dkinter.widgets.Label import Label
    from dkinter.widgets.Button import Button
    from dkinter.widgets.Entry import Entry
    from dkinter.widgets.Text import Text
    from dkinter.widgets.Frame import Frame
    from dkinter.widgets.Checkbutton import Checkbutton
    from dkinter.widgets.Radiobutton import Radiobutton


class PlaceLayoutItem:
    def __init__(
        self,
        widget: Label | Button | Entry | Text | Frame | Checkbutton | Radiobutton,
        x: int = 0,
        y: int = 0,
        width: int | None = None,
        height: int | None = None,
        relx: float | None = None,
        rely: float | None = None,
        relwidth: float | None = None,
        relheight: float | None = None,
        anchor: str = "nw",
    ) -> None:
        self.widget = widget
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.relx = relx
        self.rely = rely
        self.relwidth = relwidth
        self.relheight = relheight
        self.anchor = anchor


class PlaceLayout:
    def __init__(self, items: list[PlaceLayoutItem] | None = None) -> None:
        self.items = items or []
