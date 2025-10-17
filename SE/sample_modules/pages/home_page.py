# modules/pages/home_page.py
import tkinter as tk
from sample_modules.utilities import clear_frame

def show_home(sidebar_frame, main_frame):
    # Clear both sidebar and main area
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    # Sidebar section
    tk.Label(
        sidebar_frame,
        text="Navigation",
        bg="#edf1f6",
        font=("Arial", 13, "bold")
    ).pack(pady=10)

    tk.Button(
        sidebar_frame,
        text="Welcome",
        width=20,
        command=lambda: show_home(sidebar_frame, main_frame)
    ).pack(pady=3)

    # Main area content
    tk.Label(
        main_frame,
        text="Welcome to Peer-to-Peer Rental Hub",
        bg="white",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    tk.Label(
        main_frame,
        text="Rent and share items securely between verified users.",
        bg="white",
        font=("Arial", 12)
    ).pack(pady=5)
