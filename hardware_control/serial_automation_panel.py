"""Serial Automation Control Panel.

A Tkinter desktop interface for sending mode commands and manual servo
angles over a serial port (e.g., to an Arduino or ESP32 controller).
"""

import time
import tkinter as tk
from tkinter import messagebox
import serial

SERIAL_PORT = "COM5"
BAUD_RATE = 9600


class AutomationControlPanel:
    """GUI controller for serial-connected actuators and operating modes."""

    def __init__(self, root: tk.Tk, port: str = SERIAL_PORT, baudrate: int = BAUD_RATE) -> None:
        self.root = root
        self.port = port
        self.ser = None

        self.root.title("Automation Controller")
        self.root.geometry("400x600")
        self.root.configure(bg="#1a1a1a")

        try:
            self.ser = serial.Serial(self.port, baudrate, timeout=1)
            time.sleep(2)
        except serial.SerialException as exc:
            messagebox.showerror(
                "Serial Connection Error",
                f"Unable to connect on {self.port}.\nDetails: {exc}",
            )
            self.root.destroy()
            return

        tk.Label(
            root,
            text="ENGINEERING CONTROL",
            font=("Courier", 16, "bold"),
            bg="#1a1a1a",
            fg="#00ff00",
        ).pack(pady=20)

        self.create_mode_button("MODE 0: LED 1 + Servo 0", "0", "#2ecc71")
        self.create_mode_button("MODE 1: LED 2 + Servo 90", "1", "#3498db")
        self.create_mode_button("MODE 2: EMERGENCY + STEPPER", "2", "#e74c3c")

        tk.Label(
            root,
            text="Manual Servo Angle",
            bg="#1a1a1a",
            fg="white",
        ).pack(pady=(30, 0))

        self.slider = tk.Scale(
            root,
            from_=0,
            to=180,
            orient="horizontal",
            length=300,
            bg="#333333",
            fg="white",
            highlightthickness=0,
            command=self.move_servo,
        )
        self.slider.pack(pady=10)

        self.status = tk.Label(
            root,
            text=f"SYSTEM READY ({self.port})",
            bg="#1a1a1a",
            fg="#7f8c8d",
        )
        self.status.pack(pady=40)

    def create_mode_button(self, text: str, command_value: str, color: str) -> None:
        tk.Button(
            self.root,
            text=text,
            bg=color,
            fg="white",
            font=("Arial", 10, "bold"),
            width=30,
            height=2,
            command=lambda: self.send_command(command_value),
        ).pack(pady=10)

    def send_command(self, value: str) -> None:
        if self.ser and self.ser.is_open:
            self.ser.write(value.encode("utf-8"))
            self.status.config(text=f"Sent: Mode {value}")

    def move_servo(self, angle: str) -> None:
        if self.ser and self.ser.is_open:
            self.ser.write(f"S{angle}".encode("utf-8"))
            self.status.config(text=f"Servo: {angle} degrees")

    def close(self) -> None:
        if self.ser and self.ser.is_open:
            self.ser.close()
        self.root.destroy()


def main() -> None:
    window = tk.Tk()
    app = AutomationControlPanel(window)
    if app.ser is not None:
        window.protocol("WM_DELETE_WINDOW", app.close)
        window.mainloop()


if __name__ == "__main__":
    main()
