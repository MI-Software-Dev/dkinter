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


class GridLayoutItem:
    def __init__(
        self,
        widget: Label | Button | Entry | Text | Frame | Checkbutton | Radiobutton,
        row: int,
        column: int,
        rowspan: int = 1,
        columnspan: int = 1,
        padx: int = 0,
        pady: int = 0,
        sticky: str = "",
    ) -> None:
        self.widget = widget
        self.row = row
        self.column = column
        self.rowspan = rowspan
        self.columnspan = columnspan
        self.padx = padx
        self.pady = pady
        self.sticky = sticky


class GridLayout:
    def __init__(
        self,
        items: list[GridLayoutItem] | None = None,
        column_weights: dict[int, int] | None = None,
        row_weights: dict[int, int] | None = None,
    ) -> None:
        self.items = items or []
        self.column_weights = column_weights or {}
        self.row_weights = row_weights or {}
