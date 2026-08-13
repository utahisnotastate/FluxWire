# Getting started

This page is the shortest path from zero to a running example. If you have never programmed, read [For everyone](for-everyone.md) first. If a child is learning, use [For parents](for-parents.md) or [For kids](for-kids.md).

## What you need

**On the computer**

- Python 3.8 or newer
- This repository cloned from [github.com/utahisnotastate/FluxWire](https://github.com/utahisnotastate/FluxWire)

**Optional, for a real board**

- A MicroPython board (ESP32 or Raspberry Pi Pico / RP2040 are the intended targets)
- A USB cable that actually carries data (charge-only cables fail mysteriously)
- [Safety](safety.md) read and followed

You can learn the whole idea **without any hardware** by running the thermostat example on the computer.

## 1. Install FluxWire

In a terminal, from the repo root:

```bash
python -m pip install -e .
```

That installs the `fluxwire` package and the `flux-deploy` command in editable mode, so local code changes are picked up immediately.

## 2. Simulate on the computer

```bash
python examples/smart_thermostat.py
```

You should see the 75.0 °C update do nothing (below the threshold) and the 85.0 °C update fire the fan wire, then the LED wire.

That run never talks to USB. It is the safe way to practice.

## 3. Write your own circuit (host side)

```python
from fluxwire import Component, Wire, Circuit, threshold

button = Component("Button", pin=4, mode="DIGITAL_IN")
lamp = Component("Lamp", pin=2, mode="DIGITAL_OUT")

circuit = Circuit()
circuit.add(button)
circuit.add(lamp)

wire = Wire(button, lamp, name="Button_to_Lamp")
wire.add_logic(threshold(1))
circuit.add(wire)

button.update(1)
```

Rules that matter:

- Every `Component` and `Wire` you care about must be `circuit.add(...)`'d. Creating a `Wire` attaches it to the source immediately for simulation; adding it to the `Circuit` is what the compiler will see.
- `Component.update(...)` is how the host pretends a pin changed. On a real board, the compiler emits pin reads and IRQ handlers instead.

## 4. Compile to MicroPython

```python
from fluxwire import MicroPythonCompiler

source = MicroPythonCompiler(circuit).compile()
with open("main.py", "w", encoding="utf-8") as handle:
    handle.write(source)
print(source)
```

Read the generated file before you flash it. Confirm pin numbers match **your** board's datasheet, not the example's ESP32 pins.

**Compiler honesty:** only `threshold` and `invert_logic` are lowered into the generated IRQ body today. `map_range` and custom Python functions run in simulation only. Details: [API reference](api-reference.md) and [For developers](for-developers.md).

## 5. Flash the board

1. Install MicroPython on the board if it is not already there (see the vendor docs for ESP32 or Pico).
2. Find the serial port (Device Manager on Windows; `ls /dev/ttyUSB*` or `ls /dev/ttyACM*` on Linux/macOS).
3. Deploy:

```bash
flux-deploy --port COM3 --file main.py
```

The tool pings the REPL, copies the file to `:main.py` on the device, and resets the chip.

## If deploy fails

- Charge-only USB cable
- Wrong COM port
- Board in bootloader / not running MicroPython
- Another program (serial monitor, Arduino IDE) holding the port
- Missing driver (common on Windows for some ESP32 USB-UART chips)

Unplug, close other serial tools, try again. Do not keep resetting a board that is getting hot — see [Safety](safety.md).

## Next

- Change numbers in `examples/smart_thermostat.py` and re-run
- Read the guide for your role from [the docs index](README.md)
