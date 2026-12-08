import tkinter as tk
from queue import Empty, Queue
from PIL import Image, ImageTk, ImageSequence

class SecurityGUI:
    def __init__(self, root, toggle_callback, exit_callback):
        self.root = root
        self.toggle_callback = toggle_callback
        self.exit_callback = exit_callback
        self.events = Queue()
        self.root.title("Door Alarm System")
        self.root.geometry("400x500")
        self.root.configure(bg="#1E1E1E")

        self.status = tk.StringVar(value="Disarmed")
        self.distance = tk.StringVar(value="Distance: -- cm")

        title = tk.Label(root, text="🏠 Door Security System", font=("Arial", 18, "bold"), fg="white", bg="#1E1E1E")
        title.pack(pady=10)

        self.status_label = tk.Label(root, textvariable=self.status, font=("Arial", 14), fg="#FFD700", bg="#1E1E1E")
        self.status_label.pack(pady=5)

        self.distance_label = tk.Label(root, textvariable=self.distance, font=("Arial", 12), fg="white", bg="#1E1E1E")
        self.distance_label.pack(pady=5)
        try:
            self.locked_gif = [ImageTk.PhotoImage(img.resize((180, 180))) for img in ImageSequence.Iterator(Image.open("locked.gif"))]
            self.unlocked_gif = [ImageTk.PhotoImage(img.resize((180, 180))) for img in ImageSequence.Iterator(Image.open("unlocked.gif"))]
        except Exception as e:
            print("Error loading GIFs:", e)
            self.locked_gif = self.unlocked_gif = []

        self.gif_label = tk.Label(root, bg="#1E1E1E")
        self.gif_label.pack(pady=10)

        self.current_gif = self.unlocked_gif
        self.gif_index = 0
        self.root.after(100, self.animate_gif)
        self.root.after(100, self._process_events)
        self.button = tk.Button(root, text="Arm System", bg="green", fg="white",
                                font=("Arial", 12, "bold"), width=15, command=self.toggle)
        self.button.pack(pady=15)
        exit_button = tk.Button(root, text="Exit", bg="gray", fg="white",
                                font=("Arial", 12, "bold"), width=10, command=self.exit_callback)
        exit_button.pack(pady=10)

    def animate_gif(self):
        if not self.current_gif:
            return
        frame = self.current_gif[self.gif_index]
        self.gif_label.configure(image=frame)
        self.gif_label.image = frame
        self.gif_index = (self.gif_index + 1) % len(self.current_gif)
        self.root.after(100, self.animate_gif)

    def toggle(self):
        current = self.status.get()
        new_state = "Armed" if current == "Disarmed" else "Disarmed"
        self.status.set(new_state)
        color = "red" if new_state == "Armed" else "green"
        self.button.config(text=f"{'Disarm' if new_state == 'Armed' else 'Arm'} System", bg=color)
        self.current_gif = self.locked_gif if new_state == "Armed" else self.unlocked_gif
        self.gif_index = 0

        self.toggle_callback(new_state == "Armed")

    def update_distance(self, dist):
        self.distance.set(f"Distance: {dist:.1f} cm")

    def post_distance(self, dist):
        self.events.put(("distance", dist))

    def post_sensor_error(self, message):
        self.events.put(("error", message))

    def _process_events(self):
        while True:
            try:
                event_type, value = self.events.get_nowait()
            except Empty:
                break

            if event_type == "distance":
                self.update_distance(value)
            else:
                self.distance.set(value)

        self.root.after(100, self._process_events)
