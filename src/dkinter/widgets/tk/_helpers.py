from __future__ import annotations
import tkinter.ttk as ttk
from dkinter.state import State


def _val(v):
    return v.get() if isinstance(v, State) else v


def _sk(descriptor, fg=True, font=True) -> dict:
    kw = {}
    if font and descriptor.font is not None:
        kw["font"] = _val(descriptor.font)
    if fg and descriptor.fg is not None:
        kw["fg"] = _val(descriptor.fg)
    if descriptor.bg is not None:
        kw["bg"] = _val(descriptor.bg)
    return kw


def _bind(state, widget, config_key):
    if isinstance(state, State):
        state._on_change(lambda v: widget.config(**{config_key: v}))


def _bind_sk(descriptor, w, fg=True, bg=True, font=True):
    if fg and isinstance(descriptor.fg, State):
        descriptor.fg._on_change(lambda v: w.config(fg=v))
    if bg and isinstance(descriptor.bg, State):
        descriptor.bg._on_change(lambda v: w.config(bg=v))
    if font and isinstance(descriptor.font, State):
        descriptor.font._on_change(lambda v: w.config(font=v))


def _ttk_style(descriptor, base: str) -> str | None:
    cfg = {}
    if descriptor.font is not None:
        cfg["font"] = _val(descriptor.font)
    if descriptor.fg is not None:
        cfg["foreground"] = _val(descriptor.fg)
    if descriptor.bg is not None:
        cfg["background"] = _val(descriptor.bg)
        if base == "TEntry":
            cfg["fieldbackground"] = _val(descriptor.bg)
    if not cfg:
        return None
    name = f"Dk{id(descriptor)}.{base}"
    ttk.Style().configure(name, **cfg)
    return name


def _bind_ttk_style(descriptor, style_name: str | None, base: str):
    if style_name is None:
        return
    if not any(isinstance(x, State) for x in [descriptor.fg, descriptor.bg, descriptor.font]):
        return

    def _refresh(_=None):
        cfg = {}
        if descriptor.font is not None:
            cfg["font"] = _val(descriptor.font)
        if descriptor.fg is not None:
            cfg["foreground"] = _val(descriptor.fg)
        if descriptor.bg is not None:
            cfg["background"] = _val(descriptor.bg)
            if base == "TEntry":
                cfg["fieldbackground"] = _val(descriptor.bg)
        if cfg:
            ttk.Style().configure(style_name, **cfg)

    if isinstance(descriptor.fg, State):
        descriptor.fg._on_change(_refresh)
    if isinstance(descriptor.bg, State):
        descriptor.bg._on_change(_refresh)
    if isinstance(descriptor.font, State):
        descriptor.font._on_change(_refresh)
