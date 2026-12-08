# dimmer_gui.py

import tkinter as tk
from tkinter import ttk, messagebox


class DimmerGUI:
    """The Tkinter user interface for controlling the AC Dimmer."""

    def __init__(self, root, title, **callbacks):
        self.root = root
        self.root.title(title)
        self.root.geometry("400x320")
        self.root.resizable(False, False)

        # Store callbacks provided from the main controller
        self.callbacks = callbacks

        # --- Create and arrange widgets ---
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Brightness Slider ---
        self.level_label = ttk.Label(main_frame, text="Brightness: 100%", font=("Helvetica", 12))
        self.level_label.pack(pady=(0, 10))

        self.slider = ttk.Scale(
            main_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            command=self.on_slider_move
        )
        self.slider.pack(fill=tk.X, expand=True)
        self.slider.set(100)  # Start slider at 100%

        # --- Timer Section ---
        timer_frame = ttk.Frame(main_frame)
        timer_frame.pack(pady=20, fill=tk.X, expand=True)

        ttk.Label(timer_frame, text="Timer (s):").pack(side=tk.LEFT, padx=(0, 5))
        self.timer_entry = ttk.Entry(timer_frame, width=7)
        self.timer_entry.pack(side=tk.LEFT)

        ttk.Button(timer_frame, text="Set with Timer", command=self.start_timer).pack(side=tk.LEFT, padx=5)

        self.countdown_label = ttk.Label(timer_frame, text="", font=("Helvetica", 10), width=15)
        self.countdown_label.pack(side=tk.LEFT, padx=5)

        # --- Reset and Exit Buttons ---
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=(10, 0), fill=tk.X, side=tk.BOTTOM)

        ttk.Button(button_frame, text="Reset (Off)", command=self.callbacks.get('reset')).pack(side=tk.LEFT,
                                                                                               expand=True, padx=5)
        ttk.Button(button_frame, text="Exit", command=self.callbacks.get('exit')).pack(side=tk.LEFT, expand=True,
                                                                                       padx=5)

    def on_slider_move(self, value_str):
        """Called every time the slider is moved."""
        value = int(float(value_str))
        self.level_label.config(text=f"Brightness: {value}%")
        if 'slider' in self.callbacks:
            self.callbacks['slider'](value)

    def start_timer(self):
        """Validates input and calls the main timer callback."""
        try:
            duration = int(self.timer_entry.get())
            if duration <= 0: raise ValueError

            brightness = int(self.slider.get())

            if 'timer' in self.callbacks:
                self.callbacks['timer'](brightness, duration)

        except (ValueError, TypeError):
            messagebox.showerror("Invalid Input", "Please enter a valid, positive number for the duration.")

    def update_countdown_display(self, seconds_left):
        """Updates the countdown label, called from the controller."""
        if seconds_left > 0:
            self.countdown_label.config(text=f"Time left: {seconds_left}s")
        else:
            self.countdown_label.config(text="")
