# modules/pages/pay_page.py
import tkinter as tk
from sample_modules.utilities import clear_frame, popup

def show_pay(sidebar_frame, main_frame):
    
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    # ---------- Sidebar ----------
    tk.Label(
        sidebar_frame,
        text="Pay",
        bg="#edf1f6",
        font=("Arial", 13, "bold")
    ).pack(pady=10)

    tk.Button(
        sidebar_frame,
        text="Make Payment",
        width=20,
        command=lambda: pay_now(main_frame)
    ).pack(pady=3)

    # Load by default
    pay_now(main_frame)


def pay_now(main_frame):
    """Renders the payment form."""
    clear_frame(main_frame)

    tk.Label(main_frame, text="Make Payment", bg="white", font=("Arial", 16, "bold")).pack(pady=15)

    tk.Label(main_frame, text="Amount ($):", bg="white").pack()
    amt = tk.Entry(main_frame, width=40)
    amt.pack()

    tk.Button(
        main_frame,
        text="Pay Now",
        bg="#003366",
        fg="white",
        command=lambda: popup(f"Payment of ${amt.get()} Successful!")
    ).pack(pady=10)
