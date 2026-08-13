# Examples

Run from the repository root after `python -m pip install -e .`.

## `smart_thermostat.py`

Host-only simulation of:

- analog-named temperature node → fan, gated by `threshold(80.0)`
- fan → LED, through `invert_logic`

```bash
python examples/smart_thermostat.py
```

No USB device is required. Pin numbers are ESP32-flavored placeholders for when you compile; they are unused during this simulation.

See [Getting started](../docs/getting-started.md) and [Safety](../docs/safety.md) before flashing anything.
