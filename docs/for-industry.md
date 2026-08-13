# FluxWire for other industry roles

Short briefings for people who will not live in `compiler.py` but still have to say yes or no.

## Product managers

**What it is:** a way to specify “when this input changes, that output should follow, with these rules,” then try it on a laptop.

**What it is not:** a product, a cloud, a mobile app, or a certified control system.

**Ask engineering:**

- Are we targeting ESP32 MicroPython or something else? (Generator assumes ESP32-ish ADC/PWM.)
- Which rules must run on-device? Only `threshold` and `invert_logic` compile today.
- Analog or digital inputs? Analog needs extra firmware work.

**Risk:** demo on a PC, then a board that never trips because ADC is not sampled. Budget a hardware spike before a customer demo.

## QA / test

Host tests can call `Component.update` and assert sink `value`s. That is good for graph logic, not for IRQ latency, bounce, or ADC noise.

On-device: treat generated `main.py` as a build artifact. Record pin list, MicroPython version, and board revision. Do not use `while True: pass` firmware as a soak test for thermal or brownout without a watchdog strategy.

## Manufacturing / test engineering

There is no bed-of-nails integration, no fixture language, no UID burning. You could imagine a fixture as a FluxWire graph (probe → pass/fail LED), but you would still need your own analog sampling, limits in ADC counts, and safety interlocks. Keep FluxWire off the critical path of a high-voltage ICT.

## Lab / makerspace managers

- Default student path: simulation only
- Loaner boards: MicroPython pre-flashed, labeled COM behavior, data-capable cables
- SOP: [Safety](safety.md) posted; no mains; no LiPo charging at the FluxWire bench
- Storage: this repo does not include binaries; ignore local `main.py`, `.venv`, `.idea` via the project `.gitignore`

## Researchers (HCI, CS education, embedded)

The interesting object is the **IR**: named nodes, unary modifiers, None-as-gate, compile-to-IRQ. Known threats to validity if you study “event-driven embedded learning”: host equality (`!=`) vs analog noise; compiler dropping unknown modifiers silently; analog IRQs not generated. Cite the version (`1.0.0` in `pyproject.toml`) and these limitations.

## Accessibility / occupational therapy / assistive tech (exploratory)

A button-to-lamp graph is a classic AT prototype. FluxWire can help a multidisciplinary team **talk about** the graph. It does not provide debounce, long-press, fail-safe defaults, or medical-device process (ISO 14971, IEC 62304, etc.). Do not put this alpha on the only path that controls a mobility or medical load.

## Security / IT

`flux-deploy` shells out to `mpremote` against a serial port. That is a local USB trust boundary, not a networked service. Still: do not paste secrets into generated `main.py`; the thermostat example prints values. School images may block serial drivers — have a simulation fallback.

## Where to send people next

| Role | Doc |
| --- | --- |
| Need the metaphor | [For everyone](for-everyone.md) |
| Will write Python | [For developers](for-developers.md) |
| Owns the schematic | [For electrical engineers](for-electrical-engineers.md) |
| Owns the classroom | [For educators](for-educators.md) |
