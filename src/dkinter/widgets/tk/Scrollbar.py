from __future__ import annotations
from typing import TYPE_CHECKING, Literal
from dkinter.widget import Widget

if TYPE_CHECKING:
    from dkinter.state import State
    from dkinter.ref import Ref


class Scrollbar(Widget):
    def __init__(
        self,
        orient: Literal["vertical", "horizontal"] = "vertical",
        target: Ref | None = None,
        visible: bool | State[bool] = True,
        ref: Ref[Scrollbar] | None = None,
    ) -> None:
        super().__init__(visible=visible, ref=ref)
        self.orient = orient
        self.target = target
