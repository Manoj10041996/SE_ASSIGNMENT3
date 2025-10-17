# access_page.py
import tkinter as tk
from sample_modules.utilities import clear_frame, popup

def show_access(sidebar_frame, main_frame):
   
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    # ---------------- Sidebar Buttons ----------------
    tk.Label(
        sidebar_frame,
        text="Access",
        bg="#edf1f6",
        font=("Arial", 13, "bold")
    ).pack(pady=10)

    tk.Button(
        sidebar_frame,
        text="Login",
        width=20,
        command=lambda: login_page(main_frame)
    ).pack(pady=3)

    tk.Button(
        sidebar_frame,
        text="Register",
        width=20,
        command=lambda: register_page(main_frame)
    ).pack(pady=3)

    # Default view on load
    login_page(main_frame)


# ---------------- Sub-Pages ----------------
def login_page(main_frame):
    """Renders the login form."""
    clear_frame(main_frame)

    tk.Label(main_frame, text="Login", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
    tk.Label(main_frame, text="Email:", bg="white").pack()
    email = tk.Entry(main_frame, width=40)
    email.pack()

    tk.Label(main_frame, text="Password:", bg="white").pack()
    pwd = tk.Entry(main_frame, width=40, show="*")
    pwd.pack()

    tk.Button(
        main_frame,
        text="Login",
        bg="#003366",
        fg="white",
        command=lambda: popup(f"Login Successful for {email.get()}")
    ).pack(pady=10)


def register_page(main_frame):
    """Renders the registration form."""
    clear_frame(main_frame)

    tk.Label(main_frame, text="Register", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
    tk.Label(main_frame, text="Full Name:", bg="white").pack()
    name = tk.Entry(main_frame, width=40)
    name.pack()

    tk.Label(main_frame, text="Email:", bg="white").pack()
    email = tk.Entry(main_frame, width=40)
    email.pack()

    tk.Label(main_frame, text="Password:", bg="white").pack()
    pwd = tk.Entry(main_frame, width=40, show="*")
    pwd.pack()

    tk.Button(
        main_frame,
        text="Create Account",
        bg="#003366",
        fg="white",
        command=lambda: popup(f"Welcome {name.get()}! Registration Successful.")
    ).pack(pady=10)
