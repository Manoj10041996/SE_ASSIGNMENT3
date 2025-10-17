# modules/pages/decide_page.py
import tkinter as tk
from sample_modules.utilities import clear_frame, popup

def show_decide(sidebar_frame, main_frame, selected_item):
    
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    # ---------- Sidebar ----------
    tk.Label(
        sidebar_frame,
        text="Decide",
        bg="#edf1f6",
        font=("Arial", 13, "bold")
    ).pack(pady=10)

    tk.Button(
        sidebar_frame,
        text="Request Rental",
        width=20,
        command=lambda: request_form(main_frame, selected_item)
    ).pack(pady=3)

    # Load the form immediately
    request_form(main_frame, selected_item)


def request_form(main_frame, selected_item):
    """Renders the rental request form."""
    clear_frame(main_frame)

    tk.Label(main_frame, text="Request Rental", bg="white", font=("Arial", 16, "bold")).pack(pady=15)

    tk.Label(main_frame, text="Item Name:", bg="white").pack()
    item = tk.Entry(main_frame, width=50)
    item.pack()
    # Pre-fill with selected item (if any)
    if selected_item.get():
        item.insert(0, selected_item.get())

    tk.Label(main_frame, text="Start Date (MM/DD/YYYY):", bg="white").pack()
    start = tk.Entry(main_frame, width=50)
    start.pack()

    tk.Label(main_frame, text="End Date (MM/DD/YYYY):", bg="white").pack()
    end = tk.Entry(main_frame, width=50)
    end.pack()

    tk.Button(
        main_frame,
        text="Submit Request",
        bg="#003366",
        fg="white",
        command=lambda: popup(f"Rental Request Submitted for {item.get()} "
                              f"from {start.get()} to {end.get()}")
    ).pack(pady=10)
