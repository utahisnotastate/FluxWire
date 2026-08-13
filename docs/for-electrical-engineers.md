# FluxWire for electrical and electronics engineers

FluxWire is a **host-side graph** plus a **MicroPython code generator**. It is not a spice netlist, not an HDL, and not a substitute for your schematic, decoupling, or current budget.

## Intended silicon

- **ESP32** (and close cousins): digital IRQ on GPIO, ADC with `ADC.ATTN_11DB` in generated code (~0–3.3 V full scale, chip-dependent)
- **RP2040** (Pico): `machine.Pin` / `PWM` APIs are similar; **ADC attenuation calls are ESP32-specific** and will fail on Pico until the compiler grows a target flag

Treat generated `atten(...)` as ESP32-oriented. Confirm against the MicroPython port you actually flash.

## Mapping to hardware

| FluxWire | Typical hardware |
| --- | --- |
| `Component(..., mode="DIGITAL_IN")` | GPIO input. Add an external pull-up/down if you need a defined idle level; generated code does not set `Pin.PULL_UP`. |
| `DIGITAL_OUT` | GPIO output. Logic-level signal only. |
| `ANALOG_IN` | ADC channel. Respect the MCU’s analog-capable pins (ESP32: not every GPIO is an ADC). |
| `PWM_OUT` | `machine.PWM`. Duty API in generated code is `.duty(int(val))` (ESP32 0–1023 style), **not** Pico’s `duty_u16`. |

Pin numbers in examples (`34`, `15`, `2`) are **ESP32-shaped illustrations**, not a universal pinout. Pico GP34 does not exist.

## Interrupts vs analog

Digital sources compile to:

```python
pin.irq(trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING, handler=...)
```

That is edge-triggered on both edges. Mechanical switches will bounce; you will see multiple handler entries unless you debounce (RC, Schmitt, or software). The library does not debounce.

Analog sources **do not** register `irq`. The generator leaves a comment that a timer sampler is required. ESP32 SAR ADCs are not “fire when voltage crosses 80.” If you need a thermistor to trip a fan, you must sample (timer, `asyncio`, or a poll in the idle loop). The generated `while True: pass` does **not** sample ADCs. Do not flash the thermostat example and expect analog trips without adding a sampler.

## Electrical design rules the compiler will not enforce

- **3.3 V CMOS GPIO.** 5 V output from a sensor into an ESP32/RP2040 pin is a common way to kill a lab board. Level-shift or use a 3.3 V part.
- **ADC absolute maximum.** Generated `ATTN_11DB` targets ~3.3 V FS on ESP32. A 0–5 V analog signal needs a divider **and** a check that the pin is ADC-capable.
- **Source impedance.** High-Z thermistors often need a proper divider, perhaps filtering; FluxWire’s `threshold(80.0)` in the example is in **engineering units of whatever you pass to `update()`**, not automatically °C and not automatically ADC counts.
- **GPIO current.** LEDs: series resistor. Relays/motors: driver + flyback. The compiler will happily emit `Pin.value(1)` into a stall current.
- **PWM frequency.** Not set in generated code. Set `freq()` yourself or extend the compiler; default PWM frequency is port-defined.
- **Shared resources.** Two `Component`s with the same `pin` will generate two `Pin(...)` bindings — last writer in MicroPython wins, and IRQ attachments stack badly. One component per pin.

## Units and the example thermostat

`examples/smart_thermostat.py` uses `threshold(80.0)` and `temp_sensor.update(85.0)`. On the host that is a dimensionless float. On a real ESP32 ADC you would see **counts** (often 0–4095 at 12-bit), not °C. You must calibrate:

\[
T = f(\text{ADC counts})
\]

then threshold in those units, or map counts → °C in a filter. `map_range` exists for linear spans but is **not compiled** yet; use it only in simulation or lower it in `compiler.py`.

## Grounding and USB

`flux-deploy` talks UART-over-USB through `mpremote`. Common EE failure modes:

- USB ground loops when the DUT is also tied to a bench PSU
- D+/D− cables that omit data
- Boards that need BOOT / IO0 held for ROM download vs CDC REPL (MicroPython already on device uses REPL; esptool uses the ROM bootloader — different workflows)

## What to review before you ship a board

1. Pin mux vs the generated `Pin(n, ...)` list
2. Whether any source is analog (needs a sampler you write)
3. Whether every on-device filter is `threshold` or `invert_logic`
4. Drive strength and protection on every sink
5. Idle loop vs sleep current (`pass` vs `machine.idle()` / light sleep — commented, not enabled)

For firmware structure see [For developers](for-developers.md). For product/process roles see [For industry](for-industry.md).
