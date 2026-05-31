from __future__ import annotations
import tkinter as tk
import tkinter.ttk as ttk

from dkinter.widgets.tk.Label import Label
from dkinter.widgets.tk.Button import Button
from dkinter.widgets.tk.Frame import Frame
from dkinter.widgets.tk.Entry import Entry
from dkinter.widgets.tk.Checkbutton import Checkbutton
from dkinter.widgets.tk.Radiobutton import Radiobutton
from dkinter.widgets.tk.Text import Text
from dkinter.widgets.tk.Listbox import Listbox
from dkinter.widgets.tk.Spinner import Spinner
from dkinter.widgets.tk.LabelFrame import LabelFrame
from dkinter.widgets.tk.Scrollbar import Scrollbar
from dkinter.widgets.tk.Canvas import Canvas
from dkinter.widgets.ttk.Treeview import Treeview
from dkinter.widgets.ttk.Combobox import Combobox
from dkinter.widgets.ttk.Progressbar import Progressbar
from dkinter.widgets.ttk.Notebook import Notebook, Tab
import dkinter.widgets.ttk as _ttk
from dkinter.menu import Menu, MenuCommand, MenuSeparator
from dkinter.layouts.PackLayout import PackLayout
from dkinter.layouts.GridLayout import GridLayout
from dkinter.layouts.PlaceLayout import PlaceLayout
from dkinter.state import State
from dkinter.live import (
    LiveLabel, LiveButton, LiveEntry, LiveText,
    LiveCheckbutton, LiveRadiobutton, LiveListbox, LiveSpinner,
    LiveTreeview, LiveLabelFrame, LiveScrollbar, LiveCombobox,
    LiveProgressbar, LiveNotebook, LiveCanvas,
    LiveTtkCheckbutton, LiveMenubutton, LiveTtkFrame,
)
from dkinter.widgets.tk._helpers import (
    _val, _sk, _bind, _bind_sk, _ttk_style, _bind_ttk_style,
)


def _attach_context_menu(tk_widget, descriptor) -> None:
    if getattr(descriptor, "context_menu", None):
        popup = tk.Menu(tk_widget, tearoff=0)
        _populate_menu(popup, descriptor.context_menu)
        tk_widget.bind("<Button-3>", lambda e, m=popup: m.tk_popup(e.x_root, e.y_root))


def _bind_events(tk_widget, descriptor, skip_click=False):
    if not skip_click and getattr(descriptor, "on_click", None):
        tk_widget.bind("<Button-1>", lambda e: descriptor.on_click())
    if getattr(descriptor, "on_right_click", None):
        tk_widget.bind("<Button-3>", lambda e: descriptor.on_right_click())
    if getattr(descriptor, "on_double_click", None):
        tk_widget.bind("<Double-Button-1>", lambda e: descriptor.on_double_click())
    if getattr(descriptor, "on_enter", None):
        tk_widget.bind("<Enter>", lambda e: descriptor.on_enter())
    if getattr(descriptor, "on_leave", None):
        tk_widget.bind("<Leave>", lambda e: descriptor.on_leave())
    if getattr(descriptor, "on_focus_in", None):
        tk_widget.bind("<FocusIn>", lambda e: descriptor.on_focus_in())
    if getattr(descriptor, "on_focus_out", None):
        tk_widget.bind("<FocusOut>", lambda e: descriptor.on_focus_out())
    if getattr(descriptor, "on_key", None):
        tk_widget.bind("<Key>", lambda e: descriptor.on_key(e.char))
    _attach_context_menu(tk_widget, descriptor)


def _populate_menu(tk_menu: tk.Menu, menu: Menu) -> None:
    for item in menu.items:
        if isinstance(item, MenuCommand):
            tk_menu.add_command(
                label=item.label,
                command=item.on_click,
                state=tk.NORMAL if item.enabled else tk.DISABLED,
            )
        elif isinstance(item, MenuSeparator):
            tk_menu.add_separator()
        elif isinstance(item, Menu):
            submenu = tk.Menu(tk_menu, tearoff=0)
            _populate_menu(submenu, item)
            tk_menu.add_cascade(label=item.label, menu=submenu)


def _attach(w, attach_fn, forget_fn, visible):
    if isinstance(visible, State):
        if visible.get():
            attach_fn()
        visible._on_change(lambda v: attach_fn() if v else forget_fn())
    elif visible:
        attach_fn()


def _build_widget(parent, descriptor):
    if isinstance(descriptor, Label):
        w = tk.Label(parent, text=_val(descriptor.text), **_sk(descriptor))
        _bind(descriptor.text, w, "text")
        _bind_sk(descriptor, w)
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveLabel(w))
        return w
    elif isinstance(descriptor, Button):
        w = tk.Button(parent, text=_val(descriptor.text), **_sk(descriptor))
        _bind(descriptor.text, w, "text")
        _bind_sk(descriptor, w)
        if descriptor.on_click:
            w.config(command=descriptor.on_click)
        _bind_events(w, descriptor, skip_click=True)
        if descriptor.ref:
            descriptor.ref._set(LiveButton(w))
        return w
    elif isinstance(descriptor, Entry):
        var = tk.StringVar()
        if descriptor.on_change:
            var.trace_add("write", lambda *_: descriptor.on_change(var.get()))
        w = tk.Entry(parent, textvariable=var, **_sk(descriptor))
        _bind_sk(descriptor, w)
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveEntry(w))
        return w
    elif isinstance(descriptor, Text):
        w = tk.Text(parent, width=descriptor.width, height=descriptor.height, **_sk(descriptor))
        if descriptor.on_change:
            def _on_modified(_, w=w):
                if w.edit_modified():
                    descriptor.on_change(w.get("1.0", tk.END).rstrip("\n"))
                    w.edit_modified(False)
            w.bind("<<Modified>>", _on_modified)
        _bind_sk(descriptor, w)
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveText(w))
        return w
    elif isinstance(descriptor, Checkbutton):
        ck = {**_sk(descriptor)}
        if descriptor.check_bg is not None:
            ck["selectcolor"] = descriptor.check_bg
        w = tk.Checkbutton(parent, text=_val(descriptor.text), **ck)
        _bind(descriptor.text, w, "text")
        _bind_sk(descriptor, w)
        if descriptor.on_change:
            w.config(command=descriptor.on_change)
        _bind_events(w, descriptor, skip_click=True)
        if descriptor.ref:
            descriptor.ref._set(LiveCheckbutton(w))
        return w
    elif isinstance(descriptor, Radiobutton):
        rk = {**_sk(descriptor)}
        if descriptor.check_bg is not None:
            rk["selectcolor"] = descriptor.check_bg
        w = tk.Radiobutton(parent, text=_val(descriptor.text), value=descriptor.value, **rk)
        _bind(descriptor.text, w, "text")
        _bind_sk(descriptor, w)
        _bind_events(w, descriptor, skip_click=True)
        if descriptor.ref:
            descriptor.ref._set(LiveRadiobutton(w))
        return w
    elif isinstance(descriptor, Listbox):
        select_mode = {"single": tk.SINGLE, "multiple": tk.MULTIPLE, "extended": tk.EXTENDED}
        w = tk.Listbox(
            parent,
            selectmode=select_mode.get(descriptor.select_mode, tk.SINGLE),
            height=descriptor.height,
            **_sk(descriptor),
        )
        for item in _val(descriptor.items):
            w.insert(tk.END, item)
        if isinstance(descriptor.items, State):
            descriptor.items._on_change(
                lambda items, w=w: (w.delete(0, tk.END) or [w.insert(tk.END, i) for i in items])
            )
        if descriptor.on_select:
            w.bind("<<ListboxSelect>>",
                   lambda _, w=w: descriptor.on_select([w.get(i) for i in w.curselection()]))
        _bind_sk(descriptor, w)
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveListbox(w))
        return w
    elif isinstance(descriptor, Spinner):
        kwargs: dict = dict(wrap=descriptor.wrap)
        if descriptor.values is not None:
            kwargs["values"] = descriptor.values
        elif descriptor.from_ is not None and descriptor.to is not None:
            kwargs["from_"] = descriptor.from_
            kwargs["to"] = descriptor.to
            kwargs["increment"] = descriptor.increment
        var = tk.StringVar()
        if descriptor.on_change:
            var.trace_add("write", lambda *_: descriptor.on_change(var.get()))
        kwargs["textvariable"] = var
        kwargs.update(_sk(descriptor))
        w = tk.Spinbox(parent, **kwargs)
        _bind_sk(descriptor, w)
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveSpinner(w))
        return w
    elif isinstance(descriptor, Canvas):
        w = tk.Canvas(parent, width=descriptor.width, height=descriptor.height, bg=descriptor.bg)
        if descriptor.on_click:
            w.bind("<Button-1>", lambda e: descriptor.on_click(e.x, e.y))
        if descriptor.on_right_click:
            w.bind("<Button-3>", lambda e: descriptor.on_right_click(e.x, e.y))
        if descriptor.on_double_click:
            w.bind("<Double-Button-1>", lambda e: descriptor.on_double_click(e.x, e.y))
        if descriptor.on_mouse_move:
            w.bind("<Motion>", lambda e: descriptor.on_mouse_move(e.x, e.y))
        if descriptor.on_mouse_release:
            w.bind("<ButtonRelease-1>", lambda e: descriptor.on_mouse_release(e.x, e.y))
        if descriptor.on_enter:
            w.bind("<Enter>", lambda _: descriptor.on_enter())
        if descriptor.on_leave:
            w.bind("<Leave>", lambda _: descriptor.on_leave())
        if descriptor.on_key:
            w.bind("<Key>", lambda e: descriptor.on_key(e.char))
        _attach_context_menu(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveCanvas(w))
        return w
    elif isinstance(descriptor, _ttk.Label):
        style = _ttk_style(descriptor, "TLabel")
        w = ttk.Label(parent, text=_val(descriptor.text), **({"style": style} if style else {}))
        _bind(descriptor.text, w, "text")
        _bind_ttk_style(descriptor, style, "TLabel")
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveLabel(w))
        return w
    elif isinstance(descriptor, _ttk.Button):
        style = _ttk_style(descriptor, "TButton")
        w = ttk.Button(parent, text=_val(descriptor.text), **({"style": style} if style else {}))
        _bind(descriptor.text, w, "text")
        _bind_ttk_style(descriptor, style, "TButton")
        if descriptor.on_click:
            w.config(command=descriptor.on_click)
        _bind_events(w, descriptor, skip_click=True)
        if descriptor.ref:
            descriptor.ref._set(LiveButton(w))
        return w
    elif isinstance(descriptor, _ttk.Entry):
        style = _ttk_style(descriptor, "TEntry")
        var = tk.StringVar()
        if descriptor.on_change:
            var.trace_add("write", lambda *_: descriptor.on_change(var.get()))
        w = ttk.Entry(parent, textvariable=var, **({"style": style} if style else {}))
        _bind_ttk_style(descriptor, style, "TEntry")
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveEntry(w))
        return w
    elif isinstance(descriptor, _ttk.Menubutton):
        style = _ttk_style(descriptor, "TMenubutton")
        w = ttk.Menubutton(
            parent, text=_val(descriptor.text), direction=descriptor.direction,
            **({"style": style} if style else {}),
        )
        _bind(descriptor.text, w, "text")
        _bind_ttk_style(descriptor, style, "TMenubutton")
        if descriptor.menu:
            m = tk.Menu(w, tearoff=0)
            _populate_menu(m, descriptor.menu)
            w.config(menu=m)
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveMenubutton(w))
        return w
    elif isinstance(descriptor, _ttk.Checkbutton):
        style = _ttk_style(descriptor, "TCheckbutton")
        bvar = tk.BooleanVar(value=_val(descriptor.value))
        if isinstance(descriptor.value, State):
            descriptor.value._on_change(lambda v: bvar.set(v))
        if descriptor.on_change:
            bvar.trace_add("write", lambda *_: descriptor.on_change(bvar.get()))
        w = ttk.Checkbutton(
            parent, text=_val(descriptor.text), variable=bvar,
            **({"style": style} if style else {}),
        )
        _bind(descriptor.text, w, "text")
        _bind_ttk_style(descriptor, style, "TCheckbutton")
        _bind_events(w, descriptor, skip_click=True)
        if descriptor.ref:
            descriptor.ref._set(LiveTtkCheckbutton(w, bvar))
        return w
    elif isinstance(descriptor, Combobox):
        var = tk.StringVar(value=_val(descriptor.selected))
        w = ttk.Combobox(parent, textvariable=var, values=descriptor.values, state=descriptor.state)
        if isinstance(descriptor.selected, State):
            descriptor.selected._on_change(lambda v, w=w: w.set(v))
        if descriptor.on_select:
            w.bind("<<ComboboxSelected>>", lambda _, w=w: descriptor.on_select(w.get()))
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveCombobox(w))
        return w
    elif isinstance(descriptor, Progressbar):
        var = tk.DoubleVar(value=_val(descriptor.value))
        w = ttk.Progressbar(
            parent, variable=var, maximum=descriptor.maximum,
            mode=descriptor.mode, orient=descriptor.orient,
        )
        if isinstance(descriptor.value, State):
            descriptor.value._on_change(lambda v: var.set(v))
        if descriptor.ref:
            descriptor.ref._set(LiveProgressbar(w))
        return w
    elif isinstance(descriptor, Notebook):
        w = ttk.Notebook(parent)
        for tab in descriptor.tabs:
            frame = ttk.Frame(w)
            _build_layout(frame, tab.layout)
            w.add(frame, text=tab.title)
        if descriptor.on_change:
            w.bind("<<NotebookTabChanged>>",
                   lambda _, w=w: descriptor.on_change(w.index(w.select())))
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveNotebook(w))
        return w
    elif isinstance(descriptor, Treeview):
        cols = descriptor.columns
        w = ttk.Treeview(parent, columns=cols, show=descriptor.show, height=descriptor.height)
        for col in cols:
            w.heading(col, text=col)
            w.column(col, anchor="w")
        for row in _val(descriptor.rows):
            w.insert("", tk.END, values=row)
        if isinstance(descriptor.rows, State):
            def _reload_rows(rows, w=w):
                w.delete(*w.get_children())
                for row in rows:
                    w.insert("", tk.END, values=row)
            descriptor.rows._on_change(_reload_rows)
        if descriptor.on_select:
            w.bind("<<TreeviewSelect>>",
                   lambda _, w=w: descriptor.on_select(
                       [list(w.item(iid, "values")) for iid in w.selection()]))
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveTreeview(w))
        return w
    elif isinstance(descriptor, LabelFrame):
        w = tk.LabelFrame(parent, text=_val(descriptor.text), **_sk(descriptor))
        _bind(descriptor.text, w, "text")
        _bind_sk(descriptor, w)
        if descriptor.layout:
            _build_layout(w, descriptor.layout)
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveLabelFrame(w))
        return w
    elif isinstance(descriptor, Scrollbar):
        orient = tk.VERTICAL if descriptor.orient == "vertical" else tk.HORIZONTAL
        w = tk.Scrollbar(parent, orient=orient)
        if descriptor.target and descriptor.target.current:
            target_w = descriptor.target.current._widget
            if descriptor.orient == "vertical":
                w.config(command=target_w.yview)
                target_w.config(yscrollcommand=w.set)
            else:
                w.config(command=target_w.xview)
                target_w.config(xscrollcommand=w.set)
        if descriptor.ref:
            descriptor.ref._set(LiveScrollbar(w))
        return w
    elif isinstance(descriptor, _ttk.Frame):
        style = _ttk_style(descriptor, "TFrame")
        kw = {"style": style} if style else {}
        if descriptor.padding is not None:
            kw["padding"] = descriptor.padding
        w = ttk.Frame(parent, **kw)
        _bind_ttk_style(descriptor, style, "TFrame")
        if descriptor.layout:
            _build_layout(w, descriptor.layout)
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(LiveTtkFrame(w))
        return w
    elif isinstance(descriptor, Frame):
        w = tk.Frame(parent, **_sk(descriptor, fg=False, font=False))
        _bind_sk(descriptor, w, fg=False, font=False)
        _build_layout(w, descriptor.layout)
        _bind_events(w, descriptor)
        if descriptor.ref:
            descriptor.ref._set(w)
        return w
    else:
        raise TypeError(f"Unknown widget type: {type(descriptor).__name__}")


def _build_layout(parent, layout):
    if isinstance(layout, PackLayout):
        for item in layout.items:
            w = _build_widget(parent, item.widget)
            pack_opts = dict(
                side=item.side, fill=item.fill, expand=item.expand,
                padx=item.padx, pady=item.pady, anchor=item.anchor,
            )
            visible = getattr(item.widget, "visible", True)
            _attach(w, lambda w=w, opts=pack_opts: w.pack(**opts), w.pack_forget, visible)
    elif isinstance(layout, GridLayout):
        for col, weight in layout.column_weights.items():
            parent.grid_columnconfigure(col, weight=weight)
        for row, weight in layout.row_weights.items():
            parent.grid_rowconfigure(row, weight=weight)
        for item in layout.items:
            w = _build_widget(parent, item.widget)
            grid_opts = dict(
                row=item.row, column=item.column,
                rowspan=item.rowspan, columnspan=item.columnspan,
                padx=item.padx, pady=item.pady, sticky=item.sticky,
            )
            visible = getattr(item.widget, "visible", True)
            _attach(w, lambda w=w, opts=grid_opts: w.grid(**opts), w.grid_forget, visible)
    elif isinstance(layout, PlaceLayout):
        for item in layout.items:
            w = _build_widget(parent, item.widget)
            place_opts = {
                k: v for k, v in dict(
                    x=item.x, y=item.y, width=item.width, height=item.height,
                    relx=item.relx, rely=item.rely,
                    relwidth=item.relwidth, relheight=item.relheight,
                    anchor=item.anchor,
                ).items() if v is not None
            }
            visible = getattr(item.widget, "visible", True)
            _attach(w, lambda w=w, opts=place_opts: w.place(**opts), w.place_forget, visible)
