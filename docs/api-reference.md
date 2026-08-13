# API reference

Python 3.8+ on the host. Generated firmware targets MicroPython `machine`.

## `fluxwire.Component`

```python
Component(name: str, pin: int = None, mode: str = "INPUT")
```

A named hardware node. `name` is used as the MicroPython identifier in generated code — use a valid identifier (`Thermistor_ADC`, not `temp sensor`).

| Attribute | Meaning |
| --- | --- |
| `name` | Identifier / print label |
| `pin` | GPIO number for the compiler |
| `mode` | See pin modes below |
| `value` | Last value (`0.0` initially) |
| `listeners` | Callbacks invoked on change |

### `update(new_value)`

If `new_value != self.value`, store it and call each listener with the new value.

### `attach_listener(callback)`

Append a `callback(value)` used by `Wire`.

## Pin modes

| Mode string | Host meaning | Compiler output |
| --- | --- | --- |
| `INPUT` | Default digital input | `Pin(pin, Pin.IN)` |
| `DIGITAL_IN` | Digital input | same |
| `DIGITAL_OUT` | Digital output | `Pin(pin, Pin.OUT)` |
| `ANALOG_IN` | ADC | `ADC(Pin(pin))` then `atten(ADC.ATTN_11DB)` |
| `PWM_OUT` | PWM output | `PWM(Pin(pin))` |

Modes are compared as exact strings. `PWM_OUT` vs `PWM` matters.

## `fluxwire.Wire`

```python
Wire(source: Component, sink: Component, name: str = None)
```

Attaches to `source` immediately. Default `name` is `Wire_` plus 8 hex chars.

### `add_logic(modifier_func)`

Append a unary callable `val -> val | None`. Returns `self` for chaining.

```python
wire.add_logic(threshold(80.0)).add_logic(invert_logic)
```

## `fluxwire.Circuit`

```python
Circuit()
circuit.add(component_or_wire)
```

`add` stores `Wire` instances in `wires` and `Component` instances in `components`. Other types are ignored.

The compiler iterates those lists. Order of `add` is the order of generated pin setup.

## Filters (`fluxwire.filters`)

### `invert_logic(val)`

Returns `not val`. Compiler-supported.

### `threshold(limit)`

Returns `_check(val)` which returns `val` if `val >= limit`, else `None`. Compiler-supported via the closure’s first cell.

### `map_range(in_min, in_max, out_min, out_max)`

Linear map. **Simulation only** — the compiler does not emit this yet.

## `fluxwire.MicroPythonCompiler`

```python
MicroPythonCompiler(circuit: Circuit)
compiler.compile() -> str
```

Returns the full MicroPython source as one string. It does not write a file; you do.

## CLI: `flux-deploy`

```bash
flux-deploy --port COM3 --file main.py
```

| Argument | Required | Default | Purpose |
| --- | --- | --- | --- |
| `--port` | yes | — | Serial port |
| `--file` | no | `main.py` | Local file copied to the device as `:main.py` |

Equivalent:

```bash
python -m fluxwire.deploy --port COM3 --file main.py
```

(`python -m` works if you run `fluxwire/deploy.py` as a script; the installed command is `flux-deploy`.)

## Example

See [`examples/smart_thermostat.py`](../examples/smart_thermostat.py) and [Getting started](getting-started.md).
