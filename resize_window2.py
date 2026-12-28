import tkinter as tk

class Window(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hello")
        self.geometry("300x300")

        label = tk.Label(self, text="Hello there")
        label.pack()

if __name__ == "__main__":
    window = Window()
    window.mainloop()
