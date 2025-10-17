import tkinter
from dashboard.utils import clear_frame, info

def submit(frame):
    clear_frame(frame)
    f = tkinter.Frame(frame, bg="white")
    f.pack(anchor="w", padx=60, pady=30, fill="both")

    tkinter.Label(f, text="Submit Feedback", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
    entry = tkinter.Entry(f, width=50)
    entry.pack(anchor="w", pady=2)
    tkinter.Button(f, text="Submit", bg="#3b5998", fg="white",
                   command=lambda: info("Feedback", f"Feedback saved: {entry.get()}")).pack(anchor="w", pady=10)
