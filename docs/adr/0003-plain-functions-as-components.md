# ADR 0003 — Plain Functions as Components

## Status
Accepted

## Context
tkinter's conventional reuse mechanism is subclassing `tk.Frame`. A custom widget is a class that inherits from `Frame`, sets up child widgets in `__init__`, and is used like any other widget.

dkinter needed a reuse mechanism consistent with its declarative style. Two options were considered:

**Class-based**: a `Component` base class with a `build()` method returning a widget subtree. State is stored as instance attributes. Familiar to developers coming from Flutter or Android.

**Function-based**: a plain Python function that returns a widget subtree. State is declared as local variables inside the function. Each call produces an independent instance.

## Decision
Components are plain Python functions that return a widget or subtree. No base class, no `build()` method, no `self`.

```python
def counter(label: str = "Count"):
    count = State(0)
    return Frame(layout=PackLayout(items=[
        PackLayoutItem(widget=Label(text=label)),
        PackLayoutItem(widget=Label(text=count)),
        PackLayoutItem(widget=Button(text="+", on_click=lambda: count.set(count.get() + 1))),
    ]))
```

## Consequences
- No `Component` base class needs to exist in the library.
- State scoped to a component is just a local variable — standard Python scoping rules apply.
- Two calls to `counter()` produce two independent instances with separate `State` objects.
- If a component needs to expose public methods after construction, `Ref` is the mechanism — not subclassing.
- Developers familiar with tkinter's class-based style will find this unfamiliar, but it is simpler and requires less boilerplate.
