from __future__ import annotations
import tkinter as tk
import tkinter.ttk as ttk
from typing import Callable


class LiveLabel:
    def __init__(self, widget: tk.Label):
        self._widget = widget

    @property
    def text(self) -> str:
        return self._widget.cget("text")

    @text.setter
    def text(self, value: str) -> None:
        self._widget.config(text=value)

    def focus(self) -> None:
        self._widget.focus_set()


class LiveButton:
    def __init__(self, widget: tk.Button):
        self._widget = widget

    @property
    def text(self) -> str:
        return self._widget.cget("text")

    @text.setter
    def text(self, value: str) -> None:
        self._widget.config(text=value)

    def invoke(self) -> None:
        self._widget.invoke()

    def focus(self) -> None:
        self._widget.focus_set()


class LiveEntry:
    def __init__(self, widget: tk.Entry):
        self._widget = widget

    @property
    def value(self) -> str:
        return self._widget.get()

    @value.setter
    def value(self, v: str) -> None:
        self._widget.delete(0, tk.END)
        self._widget.insert(0, v)

    def focus(self) -> None:
        self._widget.focus_set()

    def clear(self) -> None:
        self._widget.delete(0, tk.END)


class LiveText:
    def __init__(self, widget: tk.Text):
        self._widget = widget

    @property
    def value(self) -> str:
        return self._widget.get("1.0", tk.END).rstrip("\n")

    @value.setter
    def value(self, v: str) -> None:
        self._widget.delete("1.0", tk.END)
        self._widget.insert("1.0", v)

    def focus(self) -> None:
        self._widget.focus_set()

    def clear(self) -> None:
        self._widget.delete("1.0", tk.END)

    def append(self, text: str) -> None:
        self._widget.insert(tk.END, text)


class LiveCheckbutton:
    def __init__(self, widget: tk.Checkbutton):
        self._widget = widget

    @property
    def text(self) -> str:
        return self._widget.cget("text")

    @text.setter
    def text(self, value: str) -> None:
        self._widget.config(text=value)

    def focus(self) -> None:
        self._widget.focus_set()


class LiveRadiobutton:
    def __init__(self, widget: tk.Radiobutton):
        self._widget = widget

    @property
    def text(self) -> str:
        return self._widget.cget("text")

    @text.setter
    def text(self, value: str) -> None:
        self._widget.config(text=value)

    def focus(self) -> None:
        self._widget.focus_set()


class LiveListbox:
    def __init__(self, widget: tk.Listbox):
        self._widget = widget

    @property
    def selected(self) -> list[str]:
        """Return the currently selected item(s)."""
        indices = self._widget.curselection()
        return [self._widget.get(i) for i in indices]

    def set_items(self, items: list[str]) -> None:
        """Replace the full list of items."""
        self._widget.delete(0, tk.END)
        for item in items:
            self._widget.insert(tk.END, item)

    def clear_selection(self) -> None:
        self._widget.selection_clear(0, tk.END)

    def focus(self) -> None:
        self._widget.focus_set()


class LiveSpinner:
    def __init__(self, widget: tk.Spinbox):
        self._widget = widget

    @property
    def value(self) -> str:
        return self._widget.get()

    @value.setter
    def value(self, v: str) -> None:
        self._widget.delete(0, tk.END)
        self._widget.insert(0, v)

    def focus(self) -> None:
        self._widget.focus_set()


class LiveTreeview:
    def __init__(self, widget: ttk.Treeview):
        self._widget = widget

    @property
    def selected(self) -> list[list[str]]:
        """Return values of all selected rows."""
        return [list(self._widget.item(iid, "values")) for iid in self._widget.selection()]

    def set_rows(self, rows: list[list[str]]) -> None:
        """Replace all rows."""
        self._widget.delete(*self._widget.get_children())
        for row in rows:
            self._widget.insert("", tk.END, values=row)

    def add_row(self, row: list[str]) -> None:
        """Append a single row."""
        self._widget.insert("", tk.END, values=row)

    def clear(self) -> None:
        self._widget.delete(*self._widget.get_children())

    def focus(self) -> None:
        self._widget.focus_set()


class LiveLabelFrame:
    def __init__(self, widget: tk.LabelFrame):
        self._widget = widget

    @property
    def text(self) -> str:
        return self._widget.cget("text")

    @text.setter
    def text(self, value: str) -> None:
        self._widget.config(text=value)

    def focus(self) -> None:
        self._widget.focus_set()


class LiveCanvas:
    def __init__(self, widget: tk.Canvas):
        self._widget = widget
        self._images: list = []  # keeps PhotoImage refs alive

    def draw_rect(self, x: int, y: int, width: int, height: int,
                  fill: str = "", outline: str = "black") -> int:
        return self._widget.create_rectangle(x, y, x + width, y + height,
                                              fill=fill, outline=outline)

    def draw_oval(self, x: int, y: int, width: int, height: int,
                  fill: str = "", outline: str = "black") -> int:
        return self._widget.create_oval(x, y, x + width, y + height,
                                         fill=fill, outline=outline)

    def draw_line(self, x1: int, y1: int, x2: int, y2: int,
                  fill: str = "black", width: int = 1) -> int:
        return self._widget.create_line(x1, y1, x2, y2, fill=fill, width=width)

    def draw_text(self, x: int, y: int, text: str,
                  fill: str = "black", font: tuple | None = None,
                  anchor: str = "nw") -> int:
        kwargs: dict = dict(text=text, fill=fill, anchor=anchor)
        if font:
            kwargs["font"] = font
        return self._widget.create_text(x, y, **kwargs)

    def draw_polygon(self, points: list[tuple[int, int]],
                     fill: str = "", outline: str = "black") -> int:
        flat = [c for point in points for c in point]
        return self._widget.create_polygon(*flat, fill=fill, outline=outline)

    def draw_arc(self, x: int, y: int, width: int, height: int,
                 start: float = 0, extent: float = 90,
                 fill: str = "", outline: str = "black") -> int:
        return self._widget.create_arc(x, y, x + width, y + height,
                                        start=start, extent=extent,
                                        fill=fill, outline=outline)

    def move(self, item_id: int, dx: int, dy: int) -> None:
        self._widget.move(item_id, dx, dy)

    def delete(self, item_id: int) -> None:
        self._widget.delete(item_id)

    def draw_image(self, x: int, y: int, path: str,
                   anchor: str = "nw") -> int:
        """Draw an image from a file path. Supports PNG and GIF natively;
        other formats require Pillow to be installed."""
        try:
            from PIL import Image, ImageTk
            img = ImageTk.PhotoImage(Image.open(path))
        except ImportError:
            img = tk.PhotoImage(file=path)
        self._images.append(img)
        return self._widget.create_image(x, y, image=img, anchor=anchor)

    def clear(self) -> None:
        self._widget.delete("all")
        self._images.clear()

    def find_at(self, x: int, y: int) -> int | None:
        """Return the id of the topmost item at (x, y), or None if empty."""
        result = self._widget.find_closest(x, y)
        return result[0] if result else None

    def tag_bind(self, item_id: int, event: str,
                 handler: Callable) -> None:
        """Bind an event directly to a canvas item."""
        self._widget.tag_bind(item_id, event, handler)

    def make_draggable(self, item_id: int) -> None:
        """Make a canvas item draggable by click-and-drag."""
        state: dict = {"x": 0, "y": 0}

        def on_press(e):
            state["x"] = e.x
            state["y"] = e.y

        def on_drag(e):
            self._widget.move(item_id, e.x - state["x"], e.y - state["y"])
            state["x"] = e.x
            state["y"] = e.y

        self._widget.tag_bind(item_id, "<Button-1>", on_press)
        self._widget.tag_bind(item_id, "<B1-Motion>", on_drag)

    def make_hoverable(self, item_id: int,
                       hover: dict, normal: dict,
                       cursor: str = "hand2") -> None:
        """Change a canvas item's appearance when the mouse hovers over it.

        Args:
            hover:  itemconfig kwargs applied on mouse enter (e.g. fill, outline, width)
            normal: itemconfig kwargs applied on mouse leave (the resting state)
            cursor: canvas cursor shown while hovering (default "hand2")
        """
        def on_enter(_):
            self._widget.itemconfig(item_id, **hover)
            self._widget.config(cursor=cursor)

        def on_leave(_):
            self._widget.itemconfig(item_id, **normal)
            self._widget.config(cursor="")

        self._widget.tag_bind(item_id, "<Enter>", on_enter)
        self._widget.tag_bind(item_id, "<Leave>", on_leave)

    def focus(self) -> None:
        self._widget.focus_set()


class LiveTtkCheckbutton:
    def __init__(self, widget: ttk.Checkbutton, var: tk.BooleanVar):
        self._widget = widget
        self._var = var

    @property
    def checked(self) -> bool:
        return self._var.get()

    @checked.setter
    def checked(self, v: bool) -> None:
        self._var.set(v)

    @property
    def text(self) -> str:
        return self._widget.cget("text")

    @text.setter
    def text(self, value: str) -> None:
        self._widget.config(text=value)

    def focus(self) -> None:
        self._widget.focus_set()


class LiveTtkFrame:
    def __init__(self, widget: ttk.Frame):
        self._widget = widget

    def focus(self) -> None:
        self._widget.focus_set()


class LiveMenubutton:
    def __init__(self, widget: ttk.Widget):
        self._widget = widget

    @property
    def text(self) -> str:
        return self._widget.cget("text")

    @text.setter
    def text(self, value: str) -> None:
        self._widget.config(text=value)

    def focus(self) -> None:
        self._widget.focus_set()


class LiveScrollbar:
    def __init__(self, widget: tk.Scrollbar):
        self._widget = widget


class LiveCombobox:
    def __init__(self, widget: ttk.Combobox):
        self._widget = widget

    @property
    def value(self) -> str:
        return self._widget.get()

    @value.setter
    def value(self, v: str) -> None:
        self._widget.set(v)

    def set_values(self, values: list[str]) -> None:
        self._widget["values"] = values

    def focus(self) -> None:
        self._widget.focus_set()


class LiveProgressbar:
    def __init__(self, widget: ttk.Progressbar):
        self._widget = widget

    @property
    def value(self) -> float:
        return float(self._widget["value"])

    @value.setter
    def value(self, v: float) -> None:
        self._widget["value"] = v

    def start(self, interval: int = 50) -> None:
        self._widget.start(interval)

    def stop(self) -> None:
        self._widget.stop()


class LiveNotebook:
    def __init__(self, widget: ttk.Notebook):
        self._widget = widget

    @property
    def selected_tab(self) -> int:
        return self._widget.index(self._widget.select())

    def select(self, index: int) -> None:
        self._widget.select(index)
