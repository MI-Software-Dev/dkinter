# ADR 0002 — Widget Descriptors Built at `.run()` Time

## Status
Accepted

## Context
dkinter widget calls (`Button(text="...")`, `Label(...)`, etc.) need to eventually produce real tkinter widgets. The question is when.

**At construction time**: calling `Button(...)` immediately creates a `tk.Button` internally. This requires a `Tk` root window to already exist, forces a specific initialization order, and causes GUI side effects during object construction.

**At `.run()` time**: calling `Button(...)` produces a plain Python descriptor object with no tkinter involvement. The actual `tk.*` widgets are created only when `app.run()` is called.

## Decision
Widget calls produce pure Python descriptor objects. No tkinter widget is created until `app.run()` walks the descriptor tree, creates the `Tk` root window, instantiates all `tk.*` widgets, wires up `State` bindings, and starts `mainloop()`.

## Consequences
- The widget tree can be built and inspected in pure Python with no display or GUI dependency — makes unit testing straightforward.
- No hidden initialization order requirement; `Tk()` is always created exactly once, inside `run()`.
- `Ref.current` is `None` before `run()` is called — accessing it before the app starts is a programming error.
- The build phase (descriptor tree → tkinter widgets) is a single, explicit moment, making it easier to add validation or debug tooling later.
