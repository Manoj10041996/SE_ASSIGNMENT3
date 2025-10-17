# modules/pages/admin_page.py
import tkinter as tk
from tkinter import ttk
from sample_modules.utilities import clear_frame

def show_admin(sidebar_frame, main_frame):
   
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    # ---------- Sidebar ----------
    tk.Label(
        sidebar_frame,
        text="Admin",
        bg="#edf1f6",
        font=("Arial", 13, "bold")
    ).pack(pady=10)

    tk.Button(
        sidebar_frame,
        text="Reports",
        width=20,
        command=lambda: show_admin(sidebar_frame, main_frame)
    ).pack(pady=3)

    # ---------- Main Admin Report ----------
    tk.Label(
        main_frame,
        text="Admin Reports",
        bg="white",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    # Table setup
    tree = ttk.Treeview(main_frame, columns=("Metric", "Value"), show="headings", height=6)
    tree.heading("Metric", text="Metric")
    tree.heading("Value", text="Value")

    # Example admin stats
    data = [
        ("Total Registered Users", "250"),
        ("Active Rentals", "48"),
        ("Pending Requests", "12"),
        ("Completed Returns", "32"),
        ("Total Revenue ($)", "1,980"),
        ("Feedback Received", "120")
    ]

    for metric, value in data:
        tree.insert("", "end", values=(metric, value))

    tree.pack(pady=10)
