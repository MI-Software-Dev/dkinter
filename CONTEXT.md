# dkinter — Domain Glossary

## Entry Point

```python
app = App(layout=..., ...)
app.run()  # builds the tkinter widget tree, then starts mainloop (blocks)
```

Widget descriptors (`Button(...)`, `Label(...)`, etc.) are plain Python objects with no tkinter side effects until `.run()` is called. At `.run()` time, dkinter walks the descriptor tree, creates the actual tkinter widgets, wires up `State` bindings, and starts `mainloop()`.

## Core Concepts

**dkinter**
A Python library that provides a declarative API over tkinter. Developers describe the UI as a tree of nested objects rather than calling imperative widget methods.

**Widget**
A UI element described as a plain Python object with keyword arguments. All widgets inherit from the `Widget` base class, which provides shared parameters: `visible`, `ref`, `context_menu`, and all event handlers (`on_click`, `on_enter`, etc.). Widgets do not carry layout parameters directly — layout is the responsibility of the enclosing layout item.

**App**
The root widget. Represents the top-level window (tkinter `Tk`). Must be the outermost container.
Properties: `title`, `width`, `height`, `resizable`, `layout`, `menu`.
Events: `on_close`, `on_key`, `on_resize`, `on_focus_in`, `on_focus_out`.

**Widget Set**
Standard widgets: `Label`, `Button`, `Entry`, `Text`, `Frame`, `LabelFrame`, `Checkbutton`, `Radiobutton`, `Listbox`, `Spinner`, `Treeview`, `Scrollbar`, `Canvas`.
ttk widgets: `Combobox`, `Progressbar`, `Notebook` (with `Tab`).

**Frame / LabelFrame**
Container widgets that hold child widgets via a layout manager. `LabelFrame` adds a titled border. Correspond to tkinter `Frame` and `LabelFrame`.

**Canvas**
A free-draw surface. Widgets are drawn imperatively via `LiveCanvas` methods after `.run()`. Supports `draw_rect`, `draw_oval`, `draw_line`, `draw_text`, `draw_polygon`, `draw_arc`. Items can be made draggable (`make_draggable`) or hoverable (`make_hoverable`). Mouse events pass `(x, y)` coordinates.

**Layout Manager**
An object attached to a container that governs how its children are arranged. Each container has exactly one layout manager; all children must be arranged by that manager:
- `PackLayout` — packs widgets sequentially
- `GridLayout` — places widgets in a row/column grid
- `PlaceLayout` — positions widgets at absolute or relative coordinates

**Layout Item** (e.g. `PackLayoutItem`, `GridLayoutItem`, `PlaceLayoutItem`)
Pairs a widget with its layout parameters for a specific layout manager. The widget is nested *inside* the layout item, not in a parallel list. A container's layout manager holds a list of layout items.

**State**
A typed, observable value: `State[T]`. Any widget property that maps to a tkinter `.config()` call can be bound to a `State` — when the value changes, the property updates automatically. `visible` is a special case requiring pack/grid/place forget+restore (not `.config()`).

`State.derived(fn)` creates a computed `State` whose value is automatically recalculated from other `State` objects. Dependencies are discovered by tracking every `.get()` call made during the first execution of `fn`.

Event handlers are plain Python functions that close over `State` objects directly — no framework-injected arguments.

**Live Wrapper** (e.g. `LiveLabel`, `LiveEntry`, `LiveCanvas`)
The object returned by `ref.current` after `.run()` is called. Provides a clean Python API over the underlying tkinter widget — property access (`label.text = "new"`), methods (`entry.clear()`, `canvas.draw_rect(...)`). The raw `tk.*` widget is not exposed.

**Ref**
A typed handle declared before the widget tree is built (`Ref[T]`). Passed to a widget via `ref=`. After `.run()`, `ref.current` holds the live wrapper for that widget. Used for imperative actions that cannot be expressed as property bindings. `ref.current` is `None` before `.run()` is called.

**Component**
A plain Python function that returns a widget subtree. State declared inside the function is local to that call — two calls produce two independent instances. No base class or special registration required.

**Event Handler**
A plain Python callable assigned to a widget event parameter (e.g. `on_click`, `on_enter`, `on_key`). Handlers take no arguments for most events. Exceptions: `on_key` passes the key character (`str`); `on_change` passes the current value (`str`); `on_select` passes selected items (`list`); `on_resize` passes `(width, height)`; Canvas mouse events pass `(x, y)`.

**Context Menu**
A right-click popup menu attached to any widget via `context_menu=Menu(items=[...])`. Built using `Menu`, `MenuCommand`, and `MenuSeparator`. When set, dkinter auto-binds `<Button-3>` and shows the popup — overrides `on_right_click` if both are set.

**MenuBar**
A window-level menubar attached to `App` via `menu=MenuBar(menus=[...])`. Contains `Menu` dropdowns, each holding `MenuCommand`, `MenuSeparator`, or nested `Menu` items.
