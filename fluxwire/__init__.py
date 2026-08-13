"""FluxWire: a reactive dataflow hardware abstraction layer for microcontrollers."""

from .core import Circuit, Component, Wire
from .compiler import MicroPythonCompiler
from .filters import invert_logic, map_range, threshold

__version__ = "1.0.0"
__all__ = [
    "Circuit",
    "Component",
    "Wire",
    "MicroPythonCompiler",
    "invert_logic",
    "map_range",
    "threshold",
]
