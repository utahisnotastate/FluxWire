# fluxwire/deploy.py
import argparse
import os
import subprocess
import sys


class FluxDeployer:
    """Copy compiled MicroPython to a board over serial with mpremote."""

    def __init__(self, port: str, baudrate: int = 115200):
        self.port = port
        self.baudrate = baudrate
        self.executable = sys.executable

    def verify_connection(self) -> bool:
        """Pings the target silicon to ensure the UART bridge is active."""
        print(f"Probing serial port {self.port} at {self.baudrate} baud...")
        try:
            cmd = [self.executable, "-m", "mpremote", "connect", self.port, "exec", "print('Silicon Active')"]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            if "Silicon Active" in result.stdout:
                print("Board responded. Connection looks good.")
                return True
        except subprocess.CalledProcessError:
            print(f"Could not reach MicroPython on {self.port}.")
            print("Check the USB cable, the COM port, and that nothing else is using the serial port.")
        return False

    def push_firmware(self, source_file: str = "main.py"):
        """Transfers the compiled code to the microcontroller and triggers a hard reboot."""
        if not os.path.exists(source_file):
            print(f"[ERROR] Source manifest '{source_file}' not found. Did you run the compiler?")
            return

        print(f"Uploading {source_file} to the board as main.py...")
        try:
            copy_cmd = [
                self.executable, "-m", "mpremote",
                "connect", self.port,
                "cp", source_file, ":main.py"
            ]
            subprocess.run(copy_cmd, check=True)
            print("Upload finished.")

            print("Resetting the board...")
            reset_cmd = [
                self.executable, "-m", "mpremote",
                "connect", self.port,
                "exec", "import machine; machine.reset()"
            ]
            subprocess.run(reset_cmd, check=True)
            print("The board is running the new firmware.")

        except subprocess.CalledProcessError as e:
            print(f"[ERROR] Transfer failed during active stream: {e}")


def main():
    parser = argparse.ArgumentParser(description="FluxWire serial deployer")
    parser.add_argument(
        "--port",
        type=str,
        required=True,
        help="Serial port (COM3 on Windows, /dev/ttyUSB0 or /dev/ttyACM0 on Linux/macOS)",
    )
    parser.add_argument(
        "--file",
        type=str,
        default="main.py",
        help="Compiled MicroPython file to upload (default: main.py)",
    )
    args = parser.parse_args()

    deployer = FluxDeployer(port=args.port)
    if deployer.verify_connection():
        deployer.push_firmware(source_file=args.file)


if __name__ == "__main__":
    main()
