# discover_page.py
import tkinter as tk
from tkinter import ttk
from sample_modules.utilities import clear_frame, popup
from sample_modules.pages.decide_page import show_decide  # allows navigation forward

def show_discover(sidebar_frame, main_frame, selected_item):
    
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    # ---------------- Sidebar ----------------
    tk.Label(
        sidebar_frame,
        text="Discover",
        bg="#edf1f6",
        font=("Arial", 13, "bold")
    ).pack(pady=10)

    tk.Button(
        sidebar_frame,
        text="Browse Items",
        width=20,
        command=lambda: browse_items(main_frame, selected_item)
    ).pack(pady=3)

    # Default load
    browse_items(main_frame, selected_item)


def browse_items(main_frame, selected_item):
    """Renders the browse items view."""
    clear_frame(main_frame)

    tk.Label(main_frame, text="Browse Items", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
    tk.Label(main_frame, text="Select an item to explore:", bg="white").pack()

    # Combobox with sample rental items
    combo = ttk.Combobox(
        main_frame,
        textvariable=selected_item,
        width=50,
        values=[
            "Canon EOS 80D – $25/day",
            "iPhone Tripod – $8/day",
            "Bosch Drill – $10/day",
            "GoPro Hero 11 – $30/day"
        ]
    )
    combo.pack(pady=8)

    # Proceed button
    tk.Button(
        main_frame,
        text="Proceed to Decide",
        bg="#003366",
        fg="white",
        command=lambda: go_to_decide(selected_item, sidebar_frame=None, main_frame=main_frame)
    ).pack(pady=8)


def go_to_decide(selected_item, sidebar_frame, main_frame):
    """Navigates to Decide module if an item is selected."""
    if selected_item.get():
        # Delay import avoids circular reference
        from modules.pages.decide_page import show_decide
        show_decide(sidebar_frame, main_frame, selected_item)
    else:
        popup("Please select an item first!")
