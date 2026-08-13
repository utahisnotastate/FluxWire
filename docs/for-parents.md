# FluxWire for parents teaching children

This guide is for an adult who wants a calm, useful session — not a pile of jargon. Pair it with [For kids](for-kids.md) and [Safety](safety.md).

## Goals that are actually reachable

After one sitting (20–40 minutes), a child can usually:

- Explain a **component**, a **wire**, and a **threshold** in their own words
- Predict what happens when the example temperature is 75 vs 85
- Change one number in the example and defend the new choice

Hardware is optional. The example runs on the computer.

## Before you start

1. Read [Safety](safety.md). Decide in advance: **simulation only** or **USB board**.
2. Install Python 3.8+ and this repo ([Getting started](getting-started.md)).
3. Run `python examples/smart_thermostat.py` yourself once so the first child-facing run is boring in a good way.
4. If you use a board: 3.3 V only, USB from the computer, LED with a resistor, no motors on GPIO pins, you handle all plugs.

## Suggested lesson (home)

**0–5 min — Story.** “A thermometer, a fan, and a light. We will write the hidden wires between them.”

**5–15 min — Run the example.** Ask:

- Why did 75 do nothing?
- Who decided 80 was the cutoff? (The `threshold(80.0)` line.)
- When the fan turns on, why might the light turn off? (`invert_logic`)

**15–25 min — One change.** Edit only the threshold. Re-run. Celebrate the prediction, not the typing speed.

**25–40 min (optional hardware).** Adult wires a single LED. Child watches the printout or the LED. Stop while it is still fun.

## How to talk about “interrupts” without a CS degree

You can say: “The chip is allowed to nap. When the button or sensor actually changes, it gets a tap on the shoulder.” That is the point of FluxWire versus a loop that asks the same question a thousand times a second.

## Frustration and safety valves

- Syntax errors are normal. Copy the example back from git if the file gets scrambled.
- If the child wants “real robots” on day one, park motors. Use simulation plus one LED.
- If anyone is tired, unplug and quit. Curiosity returns; melted USB ports do not.

## What not to promise

FluxWire is early. The on-board compiler only fully understands some of the rules (`threshold` and `invert_logic`). Custom math may work on the laptop and **not** on the chip yet. That is a useful teaching moment about “prototype vs product,” not a failure of the child.

## If you want a second session

- Draw the circuit on paper first, then find those names in the Python file
- Add a second threshold and talk about “too cold” vs “too hot”
- Read [For educators](for-educators.md) if this is becoming a club or classroom unit
