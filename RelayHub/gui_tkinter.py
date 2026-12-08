# gui_tkinter.py

import tkinter as tk
from tkinter import ttk, messagebox


class RelayControlApp:
    def __init__(self, root, relay_callback=None):
        """Initializes the GUI application."""
        self.root = root
        self.root.title("Relay Supply System")
        self.root.geometry("550x400")  # Increased window size for new widgets

        # Dictionary to hold state, labels, and timer IDs for each relay
        self.relays = {}

        # --- Main Frame ---
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Manual Control Section ---
        control_frame = ttk.LabelFrame(main_frame, text="Manual Control", padding="10")
        control_frame.pack(fill=tk.X)

        # Create controls for 4 relays
        for i in range(4):
            relay_num = i + 1
            self.create_relay_controls(control_frame, relay_num)

        # --- Status Indicator Section ---
        status_frame = ttk.LabelFrame(main_frame, text="Relay Status", padding="10")
        status_frame.pack(fill=tk.X, pady=10)

        for i in range(4):
            relay_num = i + 1
            status_label = tk.Label(status_frame, text=f"Relay {relay_num}: OFF", bg="red", fg="white", width=14,
                                    relief="solid", borderwidth=1)
            status_label.grid(row=0, column=i, padx=5, pady=5, sticky="ew")
            self.relays[relay_num]['status_label'] = status_label

        status_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)

        # --- Reset Button ---
        reset_button = ttk.Button(main_frame, text="Reset All Relays", command=self.reset_all_relays)
        reset_button.pack(pady=10)

    def create_relay_controls(self, parent, relay_num):
        """Creates the ON, OFF, and Timer widgets for a single relay."""
        # Initialize dictionary for each relay's properties
        self.relays[relay_num] = {
            'state': 'OFF',
            'timer_id': None,
            'countdown_id': None
        }

        # Label for the relay
        label = ttk.Label(parent, text=f"Relay {relay_num}:")
        label.grid(row=relay_num - 1, column=0, padx=5, pady=5, sticky="w")

        # ON/OFF Buttons
        ttk.Button(parent, text="ON", command=lambda: self.set_relay_state(relay_num, 'ON')).grid(row=relay_num - 1,
                                                                                                  column=1, padx=2,
                                                                                                  pady=5)
        ttk.Button(parent, text="OFF", command=lambda: self.set_relay_state(relay_num, 'OFF')).grid(row=relay_num - 1,
                                                                                                    column=2, padx=2,
                                                                                                    pady=5)

        # Timer Entry
        ttk.Label(parent, text="Timer (s):").grid(row=relay_num - 1, column=3, padx=(10, 2), pady=5)
        timer_entry = ttk.Entry(parent, width=5)
        timer_entry.grid(row=relay_num - 1, column=4, padx=2, pady=5)
        self.relays[relay_num]['timer_entry'] = timer_entry

        # Set Timer Button
        ttk.Button(parent, text="Set Timer", command=lambda: self.start_timer(relay_num)).grid(row=relay_num - 1,
                                                                                               column=5, padx=2, pady=5)

        # Countdown Label
        countdown_label = ttk.Label(parent, text="", width=10)
        countdown_label.grid(row=relay_num - 1, column=6, padx=5, pady=5)
        self.relays[relay_num]['countdown_label'] = countdown_label

    def set_relay_state(self, relay_num, state):
        """Controls the relay state and updates the GUI."""
        # If turning OFF, cancel any active timers for this relay
        if state == 'OFF':
            self.cancel_timer(relay_num)

        print(f"Signal: Relay {relay_num} turned {state}")
        self.relays[relay_num]['state'] = state
        self.update_status_indicator(relay_num)

    def update_status_indicator(self, relay_num):
        """Updates the color and text of the status label."""
        state = self.relays[relay_num]['state']
        status_label = self.relays[relay_num]['status_label']

        if state == 'ON':
            status_label.config(text=f"Relay {relay_num}: ON", bg="green")
        else:
            status_label.config(text=f"Relay {relay_num}: OFF", bg="red")

    def start_timer(self, relay_num):
        """Starts a countdown timer to turn a relay ON."""
        # Cancel any previously running timer for this relay first
        self.cancel_timer(relay_num)

        try:
            seconds = int(self.relays[relay_num]['timer_entry'].get())
            if seconds <= 0:
                raise ValueError

            delay_ms = seconds * 1000

            # Schedule the relay to turn ON after the delay
            timer_id = self.root.after(delay_ms, lambda: self.set_relay_state(relay_num, 'ON'))
            self.relays[relay_num]['timer_id'] = timer_id

            # Start the visual countdown
            self.update_countdown(relay_num, seconds)

        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid positive number for the timer.")

    def update_countdown(self, relay_num, seconds_left):
        """Updates the countdown label every second."""
        countdown_label = self.relays[relay_num]['countdown_label']

        if seconds_left > 0:
            countdown_label.config(text=f"{seconds_left} s")
            countdown_id = self.root.after(1000, lambda: self.update_countdown(relay_num, seconds_left - 1))
            self.relays[relay_num]['countdown_id'] = countdown_id
        else:
            # Clear label and IDs once countdown is finished
            countdown_label.config(text="")
            self.relays[relay_num]['timer_id'] = None
            self.relays[relay_num]['countdown_id'] = None

    def cancel_timer(self, relay_num):
        """Cancels an active timer and its countdown for a specific relay."""
        if self.relays[relay_num]['timer_id']:
            self.root.after_cancel(self.relays[relay_num]['timer_id'])
            self.relays[relay_num]['timer_id'] = None

        if self.relays[relay_num]['countdown_id']:
            self.root.after_cancel(self.relays[relay_num]['countdown_id'])
            self.relays[relay_num]['countdown_id'] = None

        self.relays[relay_num]['countdown_label'].config(text="")

    def reset_all_relays(self):
        """Turns off all relays and cancels all timers."""
        for i in range(4):
            relay_num = i + 1
            if self.relays[relay_num]['state'] == 'ON' or self.relays[relay_num]['timer_id'] is not None:
                self.set_relay_state(relay_num, 'OFF')  # This also cancels timers
        messagebox.showinfo("Reset", "All relays have been turned OFF and timers cancelled.")