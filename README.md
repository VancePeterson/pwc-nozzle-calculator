# WTC Nozzle Calculator

A Python application for calculating water jet nozzle performance characteristics with an intuitive dark-themed GUI.

## Overview

This tool calculates key performance metrics for water jet nozzles based on intake/exit geometry and flow rates. It's useful for designing and analyzing water jet propulsion systems, firefighting equipment, or any application involving fluid flow through converging nozzles.

## Features

- **Graphical User Interface**: Clean, dark-themed GUI built with Tkinter
- **Real-time Calculations**: Instant results as you adjust parameters
- **Comprehensive Metrics**: Calculates velocities, flow rates, thrust, and cross-sectional areas
- **Error Handling**: Validates user input and provides clear error messages
- **Pre-filled Defaults**: Comes with sensible default values for quick testing

## Installation

### Requirements

- Python 3.9 or higher
- Tkinter (usually included with Python)

### Setup

1. Clone or download this repository
2. No additional dependencies required - uses Python standard library only

```bash
python WTCNozzle.py
```

## Usage

### GUI Mode

Run the application:

```bash
python WTCNozzle.py
```

Enter your nozzle parameters:
- **Intake Diameter** (inches): Inner diameter at the nozzle entrance
- **Exit Diameter** (inches): Inner diameter at the nozzle exit
- **Flow Rate** (GPM): Water flow rate in gallons per minute
- **Nozzle Length** (inches): Length of the nozzle body

Click **Calculate** to see results.

### As a Python Module

You can also import and use the calculation function directly:

```python
from WTCNozzle import calculate_nozzle_stats

results = calculate_nozzle_stats(
    intake_diameter_in=4.0,
    exit_diameter_in=2.5,
    flow_rate_gpm=200.0,
    nozzle_length_in=6.0
)

for key, value in results.items():
    print(f"{key}: {value:.4f}")
```

## Calculations

The calculator computes the following metrics:

| Metric | Description | Formula |
|--------|-------------|---------|
| **Intake Area** | Cross-sectional area at nozzle entrance | A = ¿(d/2)≤ |
| **Exit Area** | Cross-sectional area at nozzle exit | A = ¿(d/2)≤ |
| **Velocity at Intake** | Water velocity entering the nozzle | v = Q/A |
| **Velocity at Exit** | Water velocity leaving the nozzle | v = Q/A |
| **Volume Flow Rate** | Flow rate in m≥/s | Q (converted from GPM) |
| **Mass Flow Rate** | Mass of water per second | A = ¡Q |
| **Estimated Thrust** | Thrust force produced by the jet | F = Aîv |

### Physical Principles

The calculator uses:
- **Continuity Equation**: Q = Av (conservation of mass)
- **Momentum Principle**: F = A(vÇ - vÅ) (thrust estimation)
- **Water Density**: 997 kg/m≥ at ~25∞C

## Example Output

For the default values (4" intake, 2.5" exit, 200 GPM):

```
Intake Area (m≤): 0.0081
Exit Area (m≤): 0.0032
Velocity at Intake (m/s): 1.5580
Velocity at Exit (m/s): 3.9894
Volume Flow Rate (m≥/s): 0.0126
Mass Flow Rate (kg/s): 12.5696
Estimated Thrust (N): 30.5630
```

## Technical Details

- **Unit Conversions**: Automatically converts from imperial (inches, GPM) to SI units (meters, m≥/s)
- **Precision**: All results displayed to 4 decimal places
- **Constants**: Uses standard water density at room temperature

## License

This project is open source and available for educational and commercial use.

## Contributing

Contributions, issues, and feature requests are welcome.
