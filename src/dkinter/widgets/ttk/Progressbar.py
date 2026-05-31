from __future__ import annotations
from typing import TYPE_CHECKING, Literal
from dkinter.widget import Widget

if TYPE_CHECKING:
    from dkinter.state import State
    from dkinter.ref import Ref


class Progressbar(Widget):
    def __init__(
        self,
        value: float | State[float] = 0.0,
        maximum: float = 100.0,
        mode: Literal["determinate", "indeterminate"] = "determinate",
        orient: Literal["horizontal", "vertical"] = "horizontal",
        visible: bool | State[bool] = True,
        ref: Ref[Progressbar] | None = None,
    ) -> None:
        super().__init__(visible=visible, ref=ref)
        self.value = value
        self.maximum = maximum
        self.mode = mode
        self.orient = orient
