---

# resize_window.py

A Tkinter program that resizes the window to 300x300 pixels with `geometry()`, shown with and without a class.

### How It Works

`geometry("300x300")` sets the window size to width x height in pixels. Without a class, it is called on the root window as `root.geometry("300x300")`. With a `Window` class inheriting from `tk.Tk`, it is called as `self.geometry("300x300")` inside `__init__`, because `self` is the window.

### Features

- Window size with `geometry("300x300")`
- Version without a class, using `root = tk.Tk()`
- Version with a class inheriting from `tk.Tk`
- Label with the text `Hello there`

### How to Run

```bash
python resize_window.py
```

### Expected Result

A 300x300 window opens, showing:

```
Hello there
```
