import tkinter
from dashboard.utils import clear_frame, info

def login(frame):
    clear_frame(frame)
    f = tkinter.Frame(frame, bg="white")
    f.pack(anchor="w", padx=60, pady=30, fill="both")

    tkinter.Label(f, text="User Login", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
    tkinter.Label(f, text="Email:", bg="white").pack(anchor="w")
    email = tkinter.Entry(f, width=30)
    email.pack(anchor="w", pady=2)
    tkinter.Label(f, text="Password:", bg="white").pack(anchor="w")
    pwd = tkinter.Entry(f, width=30, show="*")
    pwd.pack(anchor="w", pady=2)
    tkinter.Button(f, text="Login", bg="#3b5998", fg="white",
                   command=lambda: info("Login", f"Welcome, {email.get()}")).pack(anchor="w", pady=10)
