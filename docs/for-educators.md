# FluxWire for educators (STEM, clubs, libraries)

Use this if you are planning a class period, workshop, or after-school club. Students who only need the metaphor can stay on [For kids](for-kids.md) or [For everyone](for-everyone.md).

## Learning objectives

Learners will be able to:

1. Map a physical input → rule → physical output onto `Component`, `Wire`, and a filter
2. Contrast polling loops with event-driven (interrupt-style) updates
3. Change a threshold and predict the new behavior
4. State one electrical safety rule that applies to 3.3 V microcontroller labs

Optional extension: inspect generated MicroPython and find the IRQ handler.

## Why this library in a classroom

The host simulation is **zero BOM**. You can teach the dataflow idea on Chromebooks or lab PCs, then offer a hardware station as enrichment. That splits cleanly into:

| Station | Activity | Risk |
| --- | --- | --- |
| Laptop | Run and edit `examples/smart_thermostat.py` | None |
| Bench | Adult-supervised USB board, one LED | Low, if [Safety](safety.md) is followed |
| Advanced | Compile and `flux-deploy` | Needs serial-port literacy and pin-out checks |

## Suggested 45-minute block

1. **5 min** Demo the example. Hide the code. Ask for a story of what happened.
2. **10 min** Reveal `threshold` and `invert_logic`. Vocabulary on the board.
3. **15 min** Pair programming: change the cutoff; optional second print message.
4. **10 min** Discussion: “What would a `while True: read sensor` program be doing at 75 °C?” (Wasting checks.) FluxWire’s host path still only propagates on `update()`.
5. **5 min** Safety and “what we are not plugging in.”

A second session can introduce pin modes (`DIGITAL_IN`, `ANALOG_IN`, `DIGITAL_OUT`) using the [electrical engineer guide](for-electrical-engineers.md) at teacher level, not student level, unless this is a high-school electronics course.

## Assessment ideas (lightweight)

- Exit ticket: “Name one component and one wire in the example.”
- Predict-observe-explain table for temperatures 70, 80, 90
- For CS classes: “Which Python functions are simulated but not compiled to the board today?” (Answer: anything other than `threshold` / `invert_logic`, including `map_range`.)

## Lab constraints

- Do not let students power motors, mains, or bare LiPo packs as a first lab.
- Pre-flash MicroPython on loaner boards. First-hour bootloader fights eat the period.
- Label USB cables that are data-capable.
- Have a “simulation only” fallback for driver or permission issues (school-locked PCs often block COM ports).

## Academic honesty with generated code

Treat compiler output as **student-authored configuration compiled to firmware**, not as a mystery binary. Require students to paste or screenshot the generated IRQ handler if they flash a board. That keeps the learning in the graph they designed.
