# FluxWire

**Describe hardware as wires, not loops.**

FluxWire is a small Python library for ESP32, RP2040, and other MicroPython boards. You name the sensors and actuators, draw wires between them, and add simple rules (thresholds, invert, scale). FluxWire can simulate that graph on your computer, then compile it into interrupt-driven MicroPython that runs on the board.

Instead of an infinite `while True` poll loop, a FluxWire circuit only does work when an input actually changes.

- **Repository:** [github.com/utahisnotastate/FluxWire](https://github.com/utahisnotastate/FluxWire)
- **License:** [MIT](LICENSE)
- **Status:** early alpha — host simulation works; the MicroPython compiler currently lowers `threshold` and `invert_logic`

## Who should read which guide

| If you are… | Start here |
| --- | --- |
| A kid (about 8–14) | [docs/for-kids.md](docs/for-kids.md) |
| Not a programmer | [docs/for-everyone.md](docs/for-everyone.md) |
| A parent teaching a child | [docs/for-parents.md](docs/for-parents.md) |
| A classroom / STEM teacher | [docs/for-educators.md](docs/for-educators.md) |
| A software or firmware developer | [docs/for-developers.md](docs/for-developers.md) |
| An electrical or electronics engineer | [docs/for-electrical-engineers.md](docs/for-electrical-engineers.md) |
| A maker, hobbyist, or IoT engineer | [docs/for-makers-and-iot.md](docs/for-makers-and-iot.md) |
| A product manager, lab lead, or other role | [docs/for-industry.md](docs/for-industry.md) |

Everyone who will touch a real board should also read **[Safety](docs/safety.md)**.

More: [Getting started](docs/getting-started.md) · [API reference](docs/api-reference.md) · [Docs index](docs/README.md)

## What it looks like

```python
from fluxwire import Component, Wire, Circuit, threshold, invert_logic

temp_sensor = Component("Thermistor_ADC", pin=34, mode="ANALOG_IN")
cooling_fan = Component("Fan_PWM", pin=15, mode="DIGITAL_OUT")
status_led = Component("Warning_LED", pin=2, mode="DIGITAL_OUT")

board = Circuit()
board.add(temp_sensor)
board.add(cooling_fan)
board.add(status_led)

fan_wire = Wire(temp_sensor, cooling_fan, name="Temp_to_Fan")
fan_wire.add_logic(threshold(80.0))

led_wire = Wire(cooling_fan, status_led, name="Fan_to_LED")
led_wire.add_logic(invert_logic)

board.add(fan_wire)
board.add(led_wire)

temp_sensor.update(85.0)  # fan turns on; LED follows inverted fan state
```

Run the bundled example:

```bash
python examples/smart_thermostat.py
```

## Install

From a clone of this repo (recommended while the project is alpha):

```bash
python -m pip install -e .
```

When a release is published to PyPI:

```bash
python -m pip install fluxwire
```

You need **Python 3.8+** on the computer. The board needs **MicroPython**. USB deploy uses `mpremote`.

## Deploy to a board

1. Describe the circuit in Python (see `examples/`).
2. Compile it with `MicroPythonCompiler` and write the result to `main.py`.
3. Upload:

```bash
flux-deploy --port COM3 --file main.py
```

On Linux or macOS the port is often `/dev/ttyUSB0` or `/dev/ttyACM0`.

## Repository layout

```
fluxwire/          library (components, wires, filters, compiler, deployer)
examples/          runnable host-side demos
docs/              guides by audience
```

## Current limits (read this)

- Host simulation runs every filter you attach (`threshold`, `invert_logic`, `map_range`, or your own function).
- The MicroPython compiler currently emits native pin code for **`threshold`** and **`invert_logic`** only. Other modifiers are ignored on-device until the compiler grows.
- Analog pins are not true GPIO interrupts on typical ESP32 silicon; the generated code notes that a timer sampler is required.
- This is not a substitute for a schematic, fuse, or current-limit resistor. See [Safety](docs/safety.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Issues and pull requests are welcome at [the GitHub repo](https://github.com/utahisnotastate/FluxWire).
