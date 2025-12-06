import tkinter as tk
from datetime import datetime

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hello, Tk on Chromebook")
        self.geometry("420x200")
        self.resizable(False, False)

        self.label = tk.Label(self, text="Hello, Tkinter 👋", font=("Segoe UI", 18))
        self.label.pack(pady=16)

        self.clock = tk.Label(self, text="", font=("Consolas", 14))
        self.clock.pack()

        self.btn = tk.Button(self, text="Click me", command=self.on_click)
        self.btn.pack(pady=12)

        self.status = tk.Label(self, text="Ready", anchor="w")
        self.status.pack(fill="x", side="bottom")
        self.tick()

    def on_click(self):
        self.status.config(text="Button clicked!")

    def tick(self):
        self.clock.config(text=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        self.after(500, self.tick)

if __name__ == "__main__":
    App().mainloop()
