import tkinter
from dashboard.utils import clear_frame, info

def make_payment(frame):
    clear_frame(frame)
    f = tkinter.Frame(frame, bg="white")
    f.pack(anchor="w", padx=60, pady=30, fill="both")

    tkinter.Label(f, text="Make Payment", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
    tkinter.Label(f, text="Amount ($):", bg="white").pack(anchor="w")
    amt = tkinter.Entry(f, width=20)
    amt.pack(anchor="w", pady=2)

    tkinter.Button(f, text="Pay Now", bg="#3b5998", fg="white",
                   command=lambda: info("Payment", f"Payment of ${amt.get()} successful")).pack(anchor="w", pady=10)
