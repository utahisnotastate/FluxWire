# FluxWire for developers

This is the technical map of the repo: object model, simulation semantics, compiler, deployer, and the gaps you will hit.

## Architecture

```
Host Python (this repo)
  Component  --update-->  listeners  --Wire._propagate-->  modifiers  --> sink.update
  Circuit    holds the lists the compiler walks
  MicroPythonCompiler  emits a main.py string
  FluxDeployer         mpremote cp + machine.reset()
```

There is no RTOS and no network stack. The “HAL” is a graph IR plus a string-template compiler targeting MicroPython `machine.Pin` / `ADC` / `PWM`.

## Public API

Import from the package root:

```python
from fluxwire import (
    Component,
    Wire,
    Circuit,
    MicroPythonCompiler,
    invert_logic,
    threshold,
    map_range,
)
```

Full signatures: [API reference](api-reference.md).

## Simulation semantics

- `Component.update(new_value)` is a no-op if `new_value == self.value` (equality, not tolerance).
- On change, every listener is called synchronously with the new value.
- `Wire` registers `_propagate` on the source at construction time — **before** `Circuit.add(wire)`. Host tests work even if you forget to add the wire to the circuit. **The compiler will not see that wire** unless you `circuit.add(wire)`.
- Modifiers run in list order. If any returns `None`, propagation stops (high-Z / gated).
- `threshold(limit)` returns a closure named `_check`. That name is load-bearing for the compiler.
- `sink.update` may itself fire more wires (fan → LED in the example).

There is no cycle detection. A bidirectional pair of wires can recurse until Python blows the stack. Do not create cyclic graphs until that is implemented.

## Compiler pipeline

`MicroPythonCompiler.compile()` concatenates:

1. Imports: `Pin`, `ADC`, `PWM`, `time`
2. Pin setup from each `Component.mode`
3. One IRQ handler per **source** that has wires, with all of that source’s wires inlined
4. `while True: pass` idle loop

Pin modes currently recognized:

| `mode` | Generated setup |
| --- | --- |
| `INPUT`, `DIGITAL_IN` | `Pin(n, Pin.IN)` |
| `DIGITAL_OUT` | `Pin(n, Pin.OUT)` |
| `ANALOG_IN` | `ADC(Pin(n))` + `atten(ADC.ATTN_11DB)` (ESP32-oriented) |
| `PWM_OUT` | `PWM(Pin(n))` |

Unknown modes emit nothing for that component (silent skip). Analog sources do not get `.irq(...)`; a comment is emitted instead. PWM sinks use `.duty(int(val))`; other sinks use `.value(int(val))`.

### What actually lowers

The compiler inspects `modifier.__name__`:

- `_check` → reads `mod.__closure__[0].cell_contents` as the threshold and emits `if val < limit: return`
- `invert_logic` → `val = not val`

Everything else, including `map_range` (`_map`) and lambdas, is **dropped on the floor** with no error. Host and device can diverge. If you add a filter, either teach the compiler a new name or accept simulation-only behavior.

Threshold lowering uses `<` then `return` from the **entire IRQ handler**, not from a single wire. Multiple wires from one analog source will not all run if the first threshold bails. That is a compiler bug/limitation to know before you rely on fan-out.

## Deployer

`flux-deploy --port <port> --file main.py` maps to `FluxDeployer`:

1. `python -m mpremote connect <port> exec "print('Silicon Active')"`
2. `mpremote connect <port> cp <file> :main.py`
3. `mpremote connect <port> exec "import machine; machine.reset()"`

`esptool` is a declared dependency for board bring-up; this package does not wrap `esptool` yet. Flash MicroPython with vendor docs or esptool yourself.

The old `flux-migrate` console script was removed: there is no `migrator` module.

## Extending the project

Useful, small contributions:

- Lower `map_range` (`_map`) by reading closure cells `(in_min, in_max, out_min, out_max)`
- Per-wire `continue` instead of handler-level `return` on failed threshold
- Debounce helper and compiler support
- RP2040 ADC path (no `ATTN_11DB`)
- Cycle detection on `Circuit`
- Tests around `Component.update` equality and `None` gating

See [CONTRIBUTING.md](../CONTRIBUTING.md).

## Layout

| Path | Role |
| --- | --- |
| `fluxwire/core.py` | `Component`, `Wire`, `Circuit` |
| `fluxwire/filters.py` | Host-side modifiers |
| `fluxwire/compiler.py` | Graph → MicroPython text |
| `fluxwire/deploy.py` | Serial upload CLI |
| `examples/smart_thermostat.py` | Host demo |
