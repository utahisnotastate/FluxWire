# examples/smart_thermostat.py
"""Host simulation: temperature above 80 turns on a fan and inverts a status LED."""

from fluxwire import Component, Circuit, Wire, invert_logic, threshold

# 1. Define physical nodes
temp_sensor = Component("Thermistor_ADC", pin=34, mode="ANALOG_IN")
cooling_fan = Component("Fan_PWM", pin=15, mode="DIGITAL_OUT")
status_led = Component("Warning_LED", pin=2, mode="DIGITAL_OUT")

# 2. Instantiate the Circuit
motherboard = Circuit()
motherboard.add(temp_sensor)
motherboard.add(cooling_fan)
motherboard.add(status_led)

# 3. Program the wires
# Wire 1: If temperature goes over 80.0, turn on the fan.
fan_wire = Wire(source=temp_sensor, sink=cooling_fan, name="Temp_to_Fan")
fan_wire.add_logic(threshold(80.0))

# Wire 2: LED turns off if the fan is running (Inverted logic)
led_wire = Wire(source=cooling_fan, sink=status_led, name="Fan_to_LED")
led_wire.add_logic(invert_logic)

motherboard.add(fan_wire)
motherboard.add(led_wire)

# 4. Simulate a hardware state change on the host
print("--- Injecting hardware state change: Temp = 75.0 ---")
temp_sensor.update(75.0) # Below threshold, nothing happens (zero CPU waste)

print("\n--- Injecting hardware state change: Temp = 85.0 ---")
temp_sensor.update(85.0) # Triggers fan, which triggers LED inversion
