from __future__ import annotations
import tkinter.filedialog as _fd
import tkinter.messagebox as _mb
import tkinter.colorchooser as _cc


# ── File dialogs ──────────────────────────────────────────────────────────────

def open_file(
    title: str = "Open file",
    filetypes: list[tuple[str, str]] | None = None,
    initial_dir: str = "",
) -> str | None:
    """Show an open-file dialog. Returns the selected path, or None if cancelled."""
    result = _fd.askopenfilename(
        title=title,
        filetypes=filetypes or [("All files", "*.*")],
        initialdir=initial_dir or "",
    )
    return result or None


def open_files(
    title: str = "Open files",
    filetypes: list[tuple[str, str]] | None = None,
    initial_dir: str = "",
) -> list[str]:
    """Show a multi-select open-file dialog. Returns a list of paths (empty if cancelled)."""
    result = _fd.askopenfilenames(
        title=title,
        filetypes=filetypes or [("All files", "*.*")],
        initialdir=initial_dir or "",
    )
    return list(result) if result else []


def save_file(
    title: str = "Save file",
    filetypes: list[tuple[str, str]] | None = None,
    default_extension: str = "",
    initial_dir: str = "",
) -> str | None:
    """Show a save-file dialog. Returns the chosen path, or None if cancelled."""
    result = _fd.asksaveasfilename(
        title=title,
        filetypes=filetypes or [("All files", "*.*")],
        defaultextension=default_extension,
        initialdir=initial_dir or "",
    )
    return result or None


def open_directory(
    title: str = "Select folder",
    initial_dir: str = "",
) -> str | None:
    """Show a folder-picker dialog. Returns the chosen path, or None if cancelled."""
    result = _fd.askdirectory(title=title, initialdir=initial_dir or "")
    return result or None


# ── Message boxes ─────────────────────────────────────────────────────────────

def show_info(title: str, message: str) -> None:
    _mb.showinfo(title, message)


def show_warning(title: str, message: str) -> None:
    _mb.showwarning(title, message)


def show_error(title: str, message: str) -> None:
    _mb.showerror(title, message)


def ask_yes_no(title: str, message: str) -> bool:
    """Ask a yes/no question. Returns True for yes, False for no."""
    return _mb.askyesno(title, message)


def ask_ok_cancel(title: str, message: str) -> bool:
    """Ask an ok/cancel question. Returns True for ok, False for cancel."""
    return _mb.askokcancel(title, message)


def ask_retry_cancel(title: str, message: str) -> bool:
    """Ask a retry/cancel question. Returns True for retry, False for cancel."""
    return _mb.askretrycancel(title, message)


# ── Color picker ──────────────────────────────────────────────────────────────

def pick_color(
    title: str = "Pick a color",
    initial: str = "#ffffff",
) -> str | None:
    """Show a color-picker dialog. Returns a hex color string (e.g. '#ff0000'), or None if cancelled."""
    result = _cc.askcolor(color=initial, title=title)
    return result[1] if result and result[1] else None
