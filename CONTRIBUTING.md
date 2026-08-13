# Contributing to FluxWire

Thanks for taking this seriously. The public repo is [github.com/utahisnotastate/FluxWire](https://github.com/utahisnotastate/FluxWire).

## Ground rules

- Keep docs honest. If the compiler cannot lower a filter, say so.
- Do not add wall-power, motor-driver, or exploit samples. This is a 3.3 V education/HAL project.
- Match existing style: small modules, explicit pin modes, no extra frameworks.

## Setup

```bash
python -m pip install -e .
python examples/smart_thermostat.py
```

## Good first changes

- Compiler support for `map_range`
- Per-wire gating instead of `return` from the whole IRQ handler
- RP2040 vs ESP32 target flag for ADC/PWM
- Tests for `Component.update` and `None` short-circuit
- More examples that stay on the host (no new voltage domains)

## Pull requests

1. Branch from `main`
2. Include a short why in the PR body
3. Update the matching audience doc if behavior changes
4. Do not commit `.idea`, `.venv`, `__pycache__`, or generated root `main.py`

## License

MIT — see [LICENSE](LICENSE).
