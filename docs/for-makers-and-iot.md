# FluxWire for makers, hobbyists, and IoT engineers

If you already blink LEDs in MicroPython, FluxWire is a way to **name the graph** on a PC, try it without flashing, then emit a starting `main.py`.

## Hobby / makerspace

**Good fit**

- Teaching “this sensor drives that actuator when X”
- Host-only demos on a club laptop
- Digital button → LED with invert or a numeric cutoff

**Poor fit (today)**

- Wi-Fi, MQTT, OTA, dashboards — not in this repo
- PID loops, filtering beyond a linear map, RTOS tasks
- Analog trip points on-device without you adding a sampler
- Pico-specific ADC/PWM details (generator is ESP32-leaning)

Workflow: simulate → read generated code → fix pins for your board → flash with `flux-deploy`. Never flash generated code you have not read. Pin 34 on an ESP32 DevKit is not pin 34 on a Pico.

Kits: keep a USB data cable, a breadboard, 220 Ω–1 kΩ resistors, and a known-good LED. Skip motors until you have a driver board.

## IoT / product firmware

Think of FluxWire as a **bring-up and education IR**, not a field-update platform.

| Need | FluxWire | Typical IoT stack |
| --- | --- | --- |
| GPIO graph | Yes (digital IRQ path) | Yes |
| Cloud / TLS | No | Yes |
| OTA | No | Yes |
| Deterministic analog control | Not generated | You write it |
| Observability | `print` in host sim | logs, metrics |

A reasonable use in a product org: prototype the **causal graph** (which signals gate which actuators) in FluxWire, then reimplement the compiled idea in your firmware standards (ESP-IDF, Zephyr, etc.) once pins and policies are agreed.

If you do ship MicroPython in the field, treat compiler output as generated source under review: pin mux, brownout, watchdog, and debounce still belong to you.

## Practical recipe

1. Draw inputs/outputs on paper with voltages.
2. Encode them as `Component`s with modes from the [API reference](api-reference.md).
3. Simulate with `Component.update`.
4. Compile, then **diff pins against the schematic**.
5. Add any analog timer yourself if needed ([EE guide](for-electrical-engineers.md)).
6. `flux-deploy --port ... --file main.py`

## Related docs

- [Getting started](getting-started.md)
- [For developers](for-developers.md)
- [Safety](safety.md)
