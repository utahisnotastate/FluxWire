# FluxWire for kids

Welcome. FluxWire is a way to tell a tiny computer how to **connect things**, like a button to a light, without writing a giant loop that asks “is it pressed? is it pressed?” forever.

You should have a grown-up with you for any real board, wires, or USB plugs. The computer-only example is safe to try on its own.

## The toy-store version

Imagine three toys on a table:

- A **thermometer** (it notices hot and cold)
- A **fan** (it can spin)
- A **warning light** (it can glow)

A **wire** is a rule: “when the thermometer says it is too hot, turn the fan on.” Another wire can say: “when the fan is on, turn the warning light off.”

You are not soldering those wires (unless a grown-up is teaching soldering). You are **describing** them in Python, which is a language computers read.

## Words you will see

| Word | Meaning |
| --- | --- |
| **Component** | One thing: a button, a light, a sensor, a fan |
| **Wire** | A rule that carries a value from one thing to another |
| **Circuit** | The whole picture: all the things plus all the wires |
| **Threshold** | A cutoff, like “only if hotter than 80” |
| **Invert** | Flip: on becomes off, off becomes on |

## Try it on a computer (no board)

Ask a grown-up to open a terminal in the FluxWire folder and run:

```bash
python examples/smart_thermostat.py
```

Watch the story:

1. Temperature **75** — too cool to care. Nothing should turn on. That is on purpose. The program is not busy-waiting; it only reacts when a value **changes** and passes the rule.
2. Temperature **85** — hot enough. The fan wire fires. Then the LED wire fires with **invert**, so the light does the opposite of the fan.

If the numbers look weird, that is okay. Ask: “which wire ran, and why?”

## A tiny challenge

With a grown-up, open `examples/smart_thermostat.py` and change `threshold(80.0)` to `threshold(90.0)`. Run it again.

- Does 85 still turn the fan on?
- What number would you pick for “too hot” in your house?

## If you get a real board later

- Grown-ups plug in USB.
- Do not poke metal into wall outlets. Ever.
- If something smells like burning, tell an adult and step back.

Read [Safety](safety.md) with a parent. When you want more “why,” they can open [For parents](for-parents.md). When you want more “how the code works,” try [For developers](for-developers.md) together.
