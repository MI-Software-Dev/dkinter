from typing import TypeVar, Generic, Callable

T = TypeVar("T")

_tracking: list | None = None


class State(Generic[T]):
    def __init__(self, value: T) -> None:
        self._value = value
        self._listeners: list[Callable[[T], None]] = []

    def get(self) -> T:
        """Return the current value. Registers this State as a dependency when
        called inside State.derived()."""
        global _tracking
        if _tracking is not None and self not in _tracking:
            _tracking.append(self)
        return self._value

    def set(self, value: T) -> None:
        """Update the value and notify all bound widgets and derived states."""
        self._value = value
        for listener in self._listeners:
            listener(value)

    def _on_change(self, listener: Callable[[T], None]) -> None:
        self._listeners.append(listener)

    @staticmethod
    def derived(fn: Callable[[], T]) -> "State[T]":
        """Create a State whose value is automatically computed from other States.
        Dependencies are discovered by running fn() once and tracking every .get() call.
        The derived value recomputes whenever any dependency changes.

        Example:
            current = State("home")
            show_home = State.derived(lambda: current.get() == "home")
        """
        global _tracking
        _tracking = []
        try:
            initial = fn()
        finally:
            deps = _tracking
            _tracking = None

        result: State[T] = State(initial)

        def recompute(_=None):
            result.set(fn())

        for dep in deps:
            dep._on_change(recompute)

        return result
