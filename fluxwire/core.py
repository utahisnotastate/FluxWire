# fluxwire/core.py
import uuid
from typing import Any, Callable, List, Optional


class Component:
    """A named hardware node: pin, sensor, or actuator."""

    def __init__(self, name: str, pin: Optional[int] = None, mode: str = "INPUT"):
        self.name = name
        self.pin = pin
        self.mode = mode
        self.value = 0.0
        self.listeners: List[Callable] = []

    def update(self, new_value: Any):
        """Apply a new value. On change, notify every attached wire."""
        if new_value != self.value:
            self.value = new_value
            for callback in self.listeners:
                callback(self.value)

    def attach_listener(self, callback: Callable):
        self.listeners.append(callback)


class Wire:
    """A conduit from source to sink, with optional modifiers on the way."""

    def __init__(self, source: Component, sink: Component, name: Optional[str] = None):
        self.id = uuid.uuid4().hex[:8]
        self.name = name or f"Wire_{self.id}"
        self.source = source
        self.sink = sink
        self.modifiers: List[Callable] = []

        # Attach the wire to the source hardware component
        self.source.attach_listener(self._propagate)

    def add_logic(self, modifier_func: Callable):
        """Program the wire: Add signal processing, thresholds, or math."""
        self.modifiers.append(modifier_func)
        return self

    def _propagate(self, value: Any):
        """The internal physics engine of the wire. Runs instantly on state change."""
        processed_value = value
        for mod in self.modifiers:
            processed_value = mod(processed_value)
            if processed_value is None:
                # Modifier returned None: treat as high-impedance and stop this hop.
                return

        print(f"[{self.name}] Transported: {value} -> {processed_value} to {self.sink.name}")
        self.sink.update(processed_value)


class Circuit:
    """Registry of components and wires for simulation and compilation."""

    def __init__(self):
        self.components = []
        self.wires = []

    def add(self, entity):
        if isinstance(entity, Wire):
            self.wires.append(entity)
        elif isinstance(entity, Component):
            self.components.append(entity)
