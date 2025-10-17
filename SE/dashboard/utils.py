import tkinter
from tkinter import messagebox

def clear_frame(frame):
    """Remove all widgets from a frame."""
    for widget in frame.winfo_children():
        widget.destroy()

def info(title, msg):
    """Quick messagebox shortcut."""
    messagebox.showinfo(title, msg)
