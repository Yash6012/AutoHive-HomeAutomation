import tkinter as tk
from queue import Empty, Queue
from PIL import Image, ImageTk, ImageSequence

class MotionGUI:
    def __init__(self, root, exit_callback):
        self.root = root
        self.exit_callback = exit_callback
        self.events = Queue()
        self.root.title("Motion Sensor Automation")
        self.root.geometry("400x500")
        self.root.configure(bg="#1E1E1E")

        tk.Label(
            self.root,
            text="💡 Motion Sensor Automation",
            font=("Arial", 18, "bold"),
            fg="white",
            bg="#1E1E1E"
        ).pack(pady=10)

        self.status = tk.StringVar(value="No Motion Detected")
        self.relay_state = tk.StringVar(value="Relay: OFF")

        self.status_label = tk.Label(
            self.root,
            textvariable=self.status,
            font=("Arial", 14),
            fg="#FFD700",
            bg="#1E1E1E"
        )
        self.status_label.pack(pady=10)

        self.relay_label = tk.Label(
            self.root,
            textvariable=self.relay_state,
            font=("Arial", 12),
            fg="gray",
            bg="#1E1E1E"
        )
        self.relay_label.pack(pady=5)
        try:
            self.light_off_img = ImageTk.PhotoImage(
                Image.open("light_off.png").resize((150, 150)), master=self.root
            )
            self.light_on_img = ImageTk.PhotoImage(
                Image.open("light_on.png").resize((150, 150)), master=self.root
            )
        except Exception as e:
            print("⚠️ Error loading images:", e)
            self.light_on_img = self.light_off_img = None
        self.bulb_label = tk.Label(self.root, bg="#1E1E1E")
        if self.light_off_img:
            self.bulb_label.config(image=self.light_off_img)
            self.bulb_label.image = self.light_off_img
        self.bulb_label.pack(pady=10)

        self.motion_gif_frames = []
        try:
            gif = Image.open("motion.gif")
            for frame in ImageSequence.Iterator(gif):
                self.motion_gif_frames.append(
                    ImageTk.PhotoImage(frame.resize((120, 120)), master=self.root)
                )
        except Exception as e:
            print("⚠️ GIF Load Error:", e)

        self.gif_label = tk.Label(self.root, bg="#1E1E1E")
        self.gif_label.pack(pady=10)
        self.gif_index = 0

        if self.motion_gif_frames:
            self.root.after(100, self.animate_gif)
        self.root.after(100, self._process_events)

        tk.Button(
            self.root,
            text="Exit",
            bg="gray",
            fg="white",
            font=("Arial", 12, "bold"),
            width=10,
            command=self.exit_callback
        ).pack(pady=15)

    def update_status(self, motion_text, relay_on):
        self.status.set(motion_text)
        if relay_on:
            self.relay_state.set("Relay: ON")
            self.relay_label.config(fg="lightgreen")
            if self.light_on_img:
                self.bulb_label.config(image=self.light_on_img)
                self.bulb_label.image = self.light_on_img
        else:
            self.relay_state.set("Relay: OFF")
            self.relay_label.config(fg="gray")
            if self.light_off_img:
                self.bulb_label.config(image=self.light_off_img)
                self.bulb_label.image = self.light_off_img

    def post_status(self, motion_text, relay_on):
        self.events.put((motion_text, relay_on))

    def _process_events(self):
        while True:
            try:
                motion_text, relay_on = self.events.get_nowait()
            except Empty:
                break
            self.update_status(motion_text, relay_on)

        self.root.after(100, self._process_events)

    def animate_gif(self):
        if not self.motion_gif_frames:
            return
        frame = self.motion_gif_frames[self.gif_index]
        self.gif_label.config(image=frame)
        self.gif_label.image = frame
        self.gif_index = (self.gif_index + 1) % len(self.motion_gif_frames)
        self.root.after(100, self.animate_gif)
