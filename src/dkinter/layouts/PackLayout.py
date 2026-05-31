from __future__ import annotations
from typing import Literal, TYPE_CHECKING

if TYPE_CHECKING:
    from dkinter.widgets.Label import Label
    from dkinter.widgets.Button import Button
    from dkinter.widgets.Entry import Entry
    from dkinter.widgets.Text import Text
    from dkinter.widgets.Frame import Frame
    from dkinter.widgets.Checkbutton import Checkbutton
    from dkinter.widgets.Radiobutton import Radiobutton

Widget = "Label | Button | Entry | Text | Frame | Checkbutton | Radiobutton"


class PackLayoutItem:
    def __init__(
        self,
        widget: Label | Button | Entry | Text | Frame | Checkbutton | Radiobutton,
        side: Literal["top", "bottom", "left", "right"] = "top",
        fill: Literal["none", "x", "y", "both"] = "none",
        expand: bool = False,
        padx: int | tuple[int, int] = 0,
        pady: int | tuple[int, int] = 0,
        anchor: Literal["n", "ne", "e", "se", "s", "sw", "w", "nw", "center"] = "center",
    ) -> None:
        self.widget = widget
        self.side = side
        self.fill = fill
        self.expand = expand
        self.padx = padx
        self.pady = pady
        self.anchor = anchor


class PackLayout:
    def __init__(self, items: list[PackLayoutItem] | None = None) -> None:
        self.items = items or []
