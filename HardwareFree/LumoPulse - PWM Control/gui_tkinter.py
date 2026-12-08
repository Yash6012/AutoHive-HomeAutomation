# pwm_gui.py

import tkinter as tk
from tkinter import ttk, messagebox

class PWMControlGUI:
    """The Tkinter user interface for controlling the PWM signal."""
    def __init__(self, root, title, pwm_callback=None, timer_callback=None, reset_callback=None, exit_callback=None):
        self.root = root
        self.root.title(title)
        self.root.geometry("350x300") # Increased window height
        self.root.resizable(False, False)

        # Callbacks for hardware control
        self.pwm_callback = pwm_callback
        self.timer_callback = timer_callback
        self.reset_callback = reset_callback
        self.exit_callback = exit_callback

        # --- Create and arrange widgets ---
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Brightness Slider ---
        self.duty_cycle_label = ttk.Label(main_frame, text="Brightness: 0%", font=("Helvetica", 12))
        self.duty_cycle_label.pack(pady=(0, 10))

        self.slider = ttk.Scale(main_frame, from_=0, to=100, orient=tk.HORIZONTAL, command=self.on_slider_move)
        self.slider.pack(fill=tk.X, expand=True)
        self.slider.set(0)

        # --- Timer Section ---
        timer_frame = ttk.Frame(main_frame)
        timer_frame.pack(pady=20, fill=tk.X)

        ttk.Label(timer_frame, text="Timer (s):").pack(side=tk.LEFT, padx=(0, 5))
        self.timer_entry = ttk.Entry(timer_frame, width=5)
        self.timer_entry.pack(side=tk.LEFT)

        ttk.Button(timer_frame, text="Set with Timer", command=self.start_timer).pack(side=tk.LEFT, padx=5)

        self.countdown_label = ttk.Label(timer_frame, text="", font=("Helvetica", 10))
        self.countdown_label.pack(side=tk.LEFT, padx=5)

        # --- Reset and Exit Buttons ---
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=(10, 0), fill=tk.X)

        ttk.Button(button_frame, text="Reset", command=self.reset_callback).pack(side=tk.LEFT, expand=True, padx=5)
        ttk.Button(button_frame, text="Exit", command=self.exit_callback).pack(side=tk.LEFT, expand=True, padx=5)

    def on_slider_move(self, value_str):
        value = int(float(value_str))
        self.duty_cycle_label.config(text=f"Brightness: {value}%")
        if self.pwm_callback:
            self.pwm_callback(value)

    def start_timer(self):
        try:
            duration = int(self.timer_entry.get())
            if duration <= 0: raise ValueError
            brightness = int(self.slider.get())
            if self.timer_callback:
                self.timer_callback(brightness, duration)
        except (ValueError, TypeError):
            messagebox.showerror("Invalid Input", "Please enter a valid, positive number.")

    def update_countdown_display(self, seconds_left):
        if seconds_left > 0:
            self.countdown_label.config(text=f"Time left: {seconds_left}s")
        else:
            self.countdown_label.config(text="")