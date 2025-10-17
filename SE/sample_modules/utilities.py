#utilities.py
from tkinter import messagebox

def clear_frame(frame):
    
    for widget in frame.winfo_children():
        widget.destroy()

def popup(msg, title="Message"):
    
    messagebox.showinfo(title, msg)
