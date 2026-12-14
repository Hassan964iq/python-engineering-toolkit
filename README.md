# Python Engineering Toolkit

A curated collection of Python scripts covering fuzzy logic control, serial hardware automation GUIs, numerical simulation, number theory utilities, and progressive Tkinter interface examples.

## Repository Structure

```text
python-engineering-toolkit/
├── fuzzy_logic/
│   └── tipping_controller.py          # Mamdani fuzzy inference tipping system
├── hardware_control/
│   └── serial_automation_panel.py     # Tkinter GUI for Arduino/serial servo & mode control
├── math_and_simulation/
│   ├── lcg_hull_dobell_checker.py     # Hull-Dobell full-period condition verifier for LCG
│   ├── weibull_inverse_transform.py   # Weibull random variate generator (inverse transform)
│   ├── prime_checker.py               # Prime number verification utility
│   └── coprime_checker.py             # GCD and relative primality (coprime) checker
├── tkinter_gui_examples/
│   ├── 01_basic_window.py             # Labels, entry field, and button callback
│   ├── 02_selection_widgets.py        # Checkbuttons, radiobuttons, and listbox
│   └── 03_advanced_widgets.py         # Message box, sliders (scales), and scrollable listbox
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Hassan964iq/python-engineering-toolkit.git
   cd python-engineering-toolkit
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage Examples

### Fuzzy Logic Controller
```bash
python fuzzy_logic/tipping_controller.py
```

### Hardware Serial Control Panel
Update SERIAL_PORT (default COM5) in hardware_control/serial_automation_panel.py to match your microcontroller port, then run:
```bash
python hardware_control/serial_automation_panel.py
```

### Math & Simulation Utilities
```bash
python math_and_simulation/lcg_hull_dobell_checker.py
python math_and_simulation/weibull_inverse_transform.py
python math_and_simulation/prime_checker.py
python math_and_simulation/coprime_checker.py
```

### Tkinter GUI Examples
```bash
python tkinter_gui_examples/01_basic_window.py
python tkinter_gui_examples/02_selection_widgets.py
python tkinter_gui_examples/03_advanced_widgets.py
```

## License

This project is licensed under the MIT License.
