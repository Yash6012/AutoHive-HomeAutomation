# sensor_gui.py

import tkinter as tk
from tkinter import ttk
import time


class SensorGUI:
    """The Tkinter user interface for the DHT11 Sensor."""

    def __init__(self, root, title, exit_callback=None):
        self.root = root
        self.root.title(title)
        self.root.geometry("350x270")  # Adjusted window size for larger button
        self.root.resizable(False, False)

        self.exit_callback = exit_callback

        # --- Create and arrange widgets ---
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Top frame for Clock ---
        top_frame = ttk.Frame(main_frame)
        top_frame.pack(fill=tk.X, side=tk.TOP, anchor='n')

        self.clock_label = ttk.Label(top_frame, text="", font=("Helvetica", 10))
        self.clock_label.pack(side=tk.RIGHT)

        # Style for the labels
        style = ttk.Style()
        style.configure("TLabel", font=("Helvetica", 12))
        style.configure("Data.TLabel", font=("Helvetica", 24, "bold"), foreground="blue")
        style.configure("Status.TLabel", font=("Helvetica", 10, "italic"))

        # Temperature Display
        ttk.Label(main_frame, text="Temperature:").pack()
        self.temp_label = ttk.Label(main_frame, text="-- °C", style="Data.TLabel")
        self.temp_label.pack(pady=(0, 10))

        # Humidity Display
        ttk.Label(main_frame, text="Humidity:").pack()
        self.humidity_label = ttk.Label(main_frame, text="-- %", style="Data.TLabel")
        self.humidity_label.pack(pady=(0, 10))

        # Status Label
        self.status_label = ttk.Label(main_frame, text="Initializing...", style="Status.TLabel")
        self.status_label.pack(side=tk.BOTTOM, pady=(10, 0))

        # Exit Button
        ttk.Button(main_frame, text="Exit", command=self.exit_callback).pack(side=tk.BOTTOM, fill=tk.X, pady=5,
                                                                             ipady=10)

        # Start the clock
        self.update_clock()

    def update_readings(self, temp, humidity):
        """Updates the temperature and humidity labels."""
        if temp is not None and humidity is not None:
            self.temp_label.config(text=f"{temp:.2f} °C")
            self.humidity_label.config(text=f"{humidity:.2f} %")
            self.status_label.config(text="Reading sensor...")
        else:
            self.status_label.config(text="Failed to get reading. Retrying...")

    def update_clock(self):
        """Updates the clock label every second."""
        now = time.strftime('%H:%M:%S')
        self.clock_label.config(text=now)
        self.root.after(1000, self.update_clock)

