from __future__ import annotations
from typing import Callable


class MenuCommand:
    def __init__(
        self,
        label: str,
        on_click: Callable[[], None] | None = None,
        enabled: bool = True,
    ) -> None:
        self.label = label
        self.on_click = on_click
        self.enabled = enabled


class MenuSeparator:
    pass


class Menu:
    def __init__(
        self,
        label: str = "",
        items: list[MenuCommand | MenuSeparator | Menu] | None = None,
    ) -> None:
        self.label = label
        self.items = items or []


class MenuBar:
    def __init__(self, menus: list[Menu] | None = None) -> None:
        self.menus = menus or []
