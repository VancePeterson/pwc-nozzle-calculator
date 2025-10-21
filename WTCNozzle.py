import math
import tkinter as tk
from tkinter import ttk

# Constants
WATER_DENSITY = 997  # kg/m^3 at ~25°C
GPM_TO_CUBIC_MPS = 6.309e-5  # 1 GPM = 6.309e-5 m^3/s

def calculate_nozzle_stats(intake_diameter_in, exit_diameter_in, flow_rate_gpm, nozzle_length_in):
    # Convert diameters from inches to meters
    intake_diameter_m = intake_diameter_in * 0.0254
    exit_diameter_m = exit_diameter_in * 0.0254
    nozzle_length_m = nozzle_length_in * 0.0254

    # Cross-sectional areas
    intake_area_m2 = math.pi * (intake_diameter_m / 2) ** 2
    exit_area_m2 = math.pi * (exit_diameter_m / 2) ** 2

    # Convert flow rate from GPM to m^3/s
    flow_rate_m3s = flow_rate_gpm * GPM_TO_CUBIC_MPS

    # Velocities using Q = A * v => v = Q / A
    velocity_inlet = flow_rate_m3s / intake_area_m2
    velocity_exit = flow_rate_m3s / exit_area_m2

    # Mass flow rate
    mass_flow_rate = flow_rate_m3s * WATER_DENSITY  # kg/s

    # Thrust approximation using momentum: F = ṁ * Δv
    thrust = mass_flow_rate * (velocity_exit - velocity_inlet)  # Newtons

    return {
        "Intake Area (m²)": intake_area_m2,
        "Exit Area (m²)": exit_area_m2,
        "Velocity at Intake (m/s)": velocity_inlet,
        "Velocity at Exit (m/s)": velocity_exit,
        "Volume Flow Rate (m³/s)": flow_rate_m3s,
        "Mass Flow Rate (kg/s)": mass_flow_rate,
        "Estimated Thrust (N)": thrust
    }

class NozzleCalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Water Jet Nozzle Calculator")
        self.root.geometry("600x500")

        # Dark theme colors
        self.bg_color = "#1e1e1e"
        self.fg_color = "#e0e0e0"
        self.input_bg = "#2d2d2d"
        self.button_bg = "#0d47a1"
        self.button_hover = "#1565c0"

        self.root.configure(bg=self.bg_color)

        # Create main frame
        main_frame = tk.Frame(root, bg=self.bg_color, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Title
        title = tk.Label(main_frame, text="Water Jet Nozzle Performance Calculator",
                        font=("Arial", 16, "bold"), bg=self.bg_color, fg=self.fg_color)
        title.pack(pady=(0, 20))

        # Input frame
        input_frame = tk.Frame(main_frame, bg=self.bg_color)
        input_frame.pack(fill=tk.X, pady=(0, 20))

        # Input fields
        self.create_input_field(input_frame, "Intake Diameter (inches):", "4.0", 0)
        self.create_input_field(input_frame, "Exit Diameter (inches):", "2.5", 1)
        self.create_input_field(input_frame, "Flow Rate (GPM):", "200.0", 2)
        self.create_input_field(input_frame, "Nozzle Length (inches):", "6.0", 3)

        # Calculate button
        calc_button = tk.Button(main_frame, text="Calculate", command=self.calculate,
                               bg=self.button_bg, fg=self.fg_color, font=("Arial", 12, "bold"),
                               relief=tk.FLAT, padx=20, pady=10, cursor="hand2")
        calc_button.pack(pady=(0, 20))

        # Results frame
        results_frame = tk.Frame(main_frame, bg=self.bg_color)
        results_frame.pack(fill=tk.BOTH, expand=True)

        results_label = tk.Label(results_frame, text="Results:", font=("Arial", 12, "bold"),
                                bg=self.bg_color, fg=self.fg_color)
        results_label.pack(anchor=tk.W, pady=(0, 10))

        # Results text widget
        self.results_text = tk.Text(results_frame, height=10, bg=self.input_bg,
                                   fg=self.fg_color, font=("Courier", 10),
                                   relief=tk.FLAT, padx=10, pady=10)
        self.results_text.pack(fill=tk.BOTH, expand=True)
        self.results_text.config(state=tk.DISABLED)

    def create_input_field(self, parent, label_text, default_value, row):
        frame = tk.Frame(parent, bg=self.bg_color)
        frame.pack(fill=tk.X, pady=5)

        label = tk.Label(frame, text=label_text, bg=self.bg_color, fg=self.fg_color,
                        font=("Arial", 10), width=25, anchor=tk.W)
        label.pack(side=tk.LEFT)

        entry = tk.Entry(frame, bg=self.input_bg, fg=self.fg_color,
                        font=("Arial", 10), relief=tk.FLAT, insertbackground=self.fg_color)
        entry.insert(0, default_value)
        entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=5)

        setattr(self, f"entry_{row}", entry)

    def calculate(self):
        try:
            intake_diameter = float(self.entry_0.get())
            exit_diameter = float(self.entry_1.get())
            flow_rate = float(self.entry_2.get())
            nozzle_length = float(self.entry_3.get())

            results = calculate_nozzle_stats(intake_diameter, exit_diameter,
                                            flow_rate, nozzle_length)

            # Display results
            self.results_text.config(state=tk.NORMAL)
            self.results_text.delete(1.0, tk.END)

            for key, value in results.items():
                self.results_text.insert(tk.END, f"{key}: {value:.4f}\n")

            self.results_text.config(state=tk.DISABLED)

        except ValueError:
            self.results_text.config(state=tk.NORMAL)
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, "Error: Please enter valid numeric values")
            self.results_text.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = NozzleCalculatorGUI(root)
    root.mainloop()
