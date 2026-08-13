# fluxwire/compiler.py
from .core import Circuit


class MicroPythonCompiler:
    """
    Transpile a Circuit graph into interrupt-driven MicroPython.
    """

    def __init__(self, circuit: Circuit):
        self.circuit = circuit
        self.code = []

    def _generate_imports(self):
        self.code.append("# --- AUTO-GENERATED FLUXWIRE HAL ---")
        self.code.append("from machine import Pin, ADC, PWM")
        self.code.append("import time")
        self.code.append("")

    def _generate_pin_setup(self):
        self.code.append("# --- HARDWARE NODE INITIALIZATION ---")
        for comp in self.circuit.components:
            if comp.mode == "INPUT" or comp.mode == "DIGITAL_IN":
                self.code.append(f"{comp.name} = Pin({comp.pin}, Pin.IN)")
            elif comp.mode == "DIGITAL_OUT":
                self.code.append(f"{comp.name} = Pin({comp.pin}, Pin.OUT)")
            elif comp.mode == "ANALOG_IN":
                self.code.append(f"{comp.name} = ADC(Pin({comp.pin}))")
                self.code.append(f"{comp.name}.atten(ADC.ATTN_11DB) # 3.3V Range")
            elif comp.mode == "PWM_OUT":
                self.code.append(f"{comp.name} = PWM(Pin({comp.pin}))")
        self.code.append("")

    def _generate_wire_logic(self):
        self.code.append("# --- TOPOLOGICAL WIRE ROUTING & INTERRUPTS ---")

        # Group wires by their source to attach to a single hardware interrupt
        source_map = {}
        for wire in self.circuit.wires:
            if wire.source not in source_map:
                source_map[wire.source] = []
            source_map[wire.source].append(wire)

        for source, wires in source_map.items():
            handler_name = f"{source.name}_irq_handler"
            self.code.append(f"def {handler_name}(pin_obj):")

            # Read the physical value immediately
            if "ANALOG" in source.mode:
                self.code.append(f"    raw_val = {source.name}.read()")
            else:
                self.code.append(f"    raw_val = pin_obj.value()")

            # Route through all attached wires
            for wire in wires:
                self.code.append(f"    # Wire: {wire.name}")
                self.code.append(f"    val = raw_val")

                # We extract the logic from the python functions and map it
                # (For complex setups, we inject the filter functions directly into the output script)
                for mod in wire.modifiers:
                    mod_name = mod.__name__
                    if mod_name == "_check":  # threshold
                        limit = mod.__closure__[0].cell_contents
                        self.code.append(f"    if val < {limit}: return")
                    elif mod_name == "invert_logic":
                        self.code.append(f"    val = not val")

                # Drive the sink
                if "PWM" in wire.sink.mode:
                    self.code.append(f"    {wire.sink.name}.duty(int(val))")
                else:
                    self.code.append(f"    {wire.sink.name}.value(int(val))")

            self.code.append("")

            # Attach the interrupt to the hardware pin
            if "ANALOG" not in source.mode:
                self.code.append(f"{source.name}.irq(trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING, handler={handler_name})")
            else:
                self.code.append("# NOTE: Analog inputs require a hardware timer for sampling.")

    def _generate_main_loop(self):
        self.code.append("")
        self.code.append("# --- IDLE ---")
        self.code.append("# CPU waits. Digital IRQs wake the handlers above.")
        self.code.append("while True:")
        self.code.append("    pass # machine.idle() can be used here for deeper sleep")

    def compile(self) -> str:
        """Assembles the final MicroPython string."""
        self._generate_imports()
        self._generate_pin_setup()
        self._generate_wire_logic()
        self._generate_main_loop()
        return "\n".join(self.code)
