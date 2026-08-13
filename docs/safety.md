# Safety

FluxWire is software. It cannot protect you from a short circuit, a wrong voltage, or a hot motor. Adults stay in charge of power, wiring, and what gets plugged into the wall.

## Hard rules

1. **Low voltage only.** Typical FluxWire boards (ESP32, Raspberry Pi Pico / RP2040) run at **3.3 V**. Do not wire this project to mains electricity (120 V / 230 V wall outlets), stove wiring, or house lighting circuits.
2. **An adult handles power.** Children may describe the circuit in Python. An adult connects USB, batteries, and any motor, relay, or heater.
3. **USB from a computer is the default power source.** Prefer a USB port or a known-good USB power brick made for the board. Avoid mystery chargers.
4. **Never drive a motor, strip, or heater straight from a GPIO pin.** Microcontroller pins source only a few milliamps. Use a transistor, MOSFET, motor driver, or relay module rated for the load, plus a flyback diode on inductive loads.
5. **Watch polarity.** Reverse USB adapters, backwards electrolytics, and swapped 3.3 V / 5 V rails destroy boards. 5 V into a 3.3 V pin can kill the chip.
6. **Stop if it is hot, smelly, or sparking.** Unplug USB first. Do not touch components that may be hot.
7. **Eye protection** when clipping wires, soldering, or working with springs and batteries.
8. **No unattended experiments** with batteries, heaters, or anything that can catch fire.

## Electrical notes (short)

| Topic | Practice |
| --- | --- |
| Logic level | ESP32 and RP2040 GPIO is 3.3 V. Do not assume 5 V tolerance. |
| ADC range | FluxWire's compiler sets ESP32 ADC attenuation to 11 dB (about 0–3.3 V). Do not feed the ADC a higher voltage. |
| Current | Budget GPIO as signal only. LEDs need a series resistor (often 220 Ω–1 kΩ). |
| Interrupts | Digital FluxWire wires compile to pin IRQs. Debounce mechanical switches in hardware or software before you trust edge counts. |
| Analog | Analog pins generally cannot use the same GPIO IRQ path. Sampling needs a timer. See the electrical engineer guide. |

## Classroom and home

- One powered board per station, on a non-flammable surface, away from drinks.
- Shared kits: inspect jumper wires for cracked insulation before class.
- If a child is frustrated, power down and switch to the **host simulation** (`python examples/smart_thermostat.py`). No silicon required.

## If something goes wrong

1. Unplug USB.
2. Remove batteries if any.
3. Do not sniff or taste flux, batteries, or melted plastic.
4. For burns or shock, use local emergency procedures. This document is not medical advice.

More hardware context: [For electrical engineers](for-electrical-engineers.md).
