# ADR 0001 — Widget Nested Inside Layout Item

## Status
Accepted

## Context
Each container in dkinter has a layout manager (`PackLayout`, `GridLayout`, `PlaceLayout`) that controls how its children are arranged. Each child needs both a widget descriptor and a set of layout parameters specific to that manager.

The obvious approach is two parallel lists on the container:
```python
Frame(
    layout=PackLayout(items=[item_a, item_b]),
    widgets=[Button(...), Label(...)],
)
```
`items[0]` applies to `widgets[0]`, and so on. But this coupling by index is fragile: inserting or removing a widget without updating the matching item at the same index silently misapplies layout parameters with no error.

## Decision
The widget lives *inside* the layout item, not in a parallel list:
```python
PackLayout(items=[
    PackLayoutItem(widget=Button(...), side=LEFT),
    PackLayoutItem(widget=Label(...), side=TOP),
])
```
Widget and its layout parameters are a single object — they cannot get out of sync.

## Consequences
- Adding, removing, or reordering children is a single operation on one list.
- The layout manager still enforces that all children use the same layout strategy (all `PackLayoutItem`, all `GridLayoutItem`, etc.).
- The `widgets=` parameter on containers is eliminated entirely.
