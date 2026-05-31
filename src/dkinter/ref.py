from typing import TypeVar, Generic

T = TypeVar("T")


class Ref(Generic[T]):
    def __init__(self, widget_type: type[T] | None = None) -> None:
        self._widget_type = widget_type
        self.current: T | None = None
        """The live widget instance. None until app.run() is called."""

    def _set(self, live_widget: T) -> None:
        self.current = live_widget
