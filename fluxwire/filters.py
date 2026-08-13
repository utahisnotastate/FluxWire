"""Host-side signal modifiers for FluxWire.

``invert_logic`` and ``threshold`` are understood by MicroPythonCompiler.
``map_range`` runs in simulation only until the compiler grows a lowering rule.
"""


def invert_logic(val):
    """Invert a digital signal (truthy/falsey)."""
    return not val


def threshold(limit: float):
    """Pass ``val`` through when ``val >= limit``; otherwise return None (gate the wire)."""

    def _check(val):
        return val if val >= limit else None

    return _check


def map_range(in_min, in_max, out_min, out_max):
    """Linearly map a span (for example ADC counts) onto another span (for example PWM duty)."""

    def _map(val):
        return (val - in_min) * (out_max - out_min) / (in_max - in_min) + out_min

    return _map
