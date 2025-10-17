# modules/pages/return_page.py
import tkinter as tk
from sample_modules.utilities import clear_frame, popup

def show_return(sidebar_frame, main_frame):
    
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    # ---------- Sidebar ----------
    tk.Label(
        sidebar_frame,
        text="Return / Feedback",
        bg="#edf1f6",
        font=("Arial", 13, "bold")
    ).pack(pady=10)

    tk.Button(
        sidebar_frame,
        text="Return Item",
        width=20,
        command=lambda: return_item(main_frame)
    ).pack(pady=3)

    tk.Button(
        sidebar_frame,
        text="Feedback",
        width=20,
        command=lambda: feedback_form(main_frame)
    ).pack(pady=3)

    # Load return form first by default
    return_item(main_frame)


def return_item(main_frame):
    """Renders the return item form."""
    clear_frame(main_frame)

    tk.Label(main_frame, text="Return Item", bg="white", font=("Arial", 16, "bold")).pack(pady=15)

    tk.Label(main_frame, text="Item Name:", bg="white").pack()
    item = tk.Entry(main_frame, width=45)
    item.pack()

    tk.Label(main_frame, text="Return Date (MM/DD/YYYY):", bg="white").pack()
    date = tk.Entry(main_frame, width=45)
    date.pack()

    tk.Button(
        main_frame,
        text="Confirm Return",
        bg="#003366",
        fg="white",
        command=lambda: popup(f"{item.get()} returned successfully on {date.get()}!")
    ).pack(pady=10)


def feedback_form(main_frame):
    """Renders the feedback submission form."""
    clear_frame(main_frame)

    tk.Label(main_frame, text="Feedback", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
    tk.Label(main_frame, text="Write your feedback:", bg="white").pack()

    fb = tk.Text(main_frame, width=50, height=5)
    fb.pack(pady=5)

    tk.Button(
        main_frame,
        text="Submit Feedback",
        bg="#003366",
        fg="white",
        command=lambda: popup("Thank you for your feedback!")
    ).pack(pady=10)
