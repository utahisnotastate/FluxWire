# FluxWire for everyone (non-technical)

You do not need to be an engineer to understand what this project is for.

## In one paragraph

A microcontroller is a very small computer, often the size of a stick of gum. People use them in thermostats, toys, plant monitors, and gadgets. Normally, programmers write a loop that checks sensors over and over. FluxWire lets someone describe **what is connected to what**, and **what rule sits on that connection**. The library can practice that description on a laptop, then (when you are ready) turn it into code the small computer understands.

## What you can do without hardware

Clone or download [the GitHub repo](https://github.com/utahisnotastate/FluxWire), install Python, and run:

```bash
python examples/smart_thermostat.py
```

That script pretends a temperature sensor changed. You will see printed lines when a “wire” carries a value. No soldering, no shop class.

## What you would need for a physical project

- A supported development board (commonly ESP32 or Raspberry Pi Pico)
- A USB cable
- An adult or technician if you are not comfortable with electronics
- The [safety notes](safety.md)

FluxWire does **not** replace a licensed electrician, a product safety test, or common sense around wall power.

## Mental model

Think of a spreadsheet, not a novel:

- **Cells** are components (inputs and outputs).
- **Formulas** are wires (they run when an input changes).
- **The workbook** is the circuit.

If a formula says “only if value ≥ 80,” nothing happens below 80. That is a threshold. If a formula says “not X,” that is invert.

## What FluxWire is not (yet)

- Not a visual drag-and-drop app (you still write a little Python, or sit with someone who does)
- Not a complete compiler for every math function
- Not a guarantee that generated code matches every board pinout — you must check the pin numbers for **your** board

If you are evaluating this for a class, a product, or a child, use the [docs index](README.md) to jump to the matching guide.
