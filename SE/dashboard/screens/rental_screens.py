import tkinter
from dashboard.utils import clear_frame, info

def manage(frame):
    clear_frame(frame)
    f = tkinter.Frame(frame, bg="white")
    f.pack(anchor="w", padx=60, pady=30)

    tkinter.Label(f, text="Rental Management", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
    tkinter.Button(f, text="Request Rental", bg="#3b5998", fg="white",
                   command=lambda: info("Rental", "Rental request submitted")).pack(anchor="w", pady=5)
    tkinter.Button(f, text="View Rentals", bg="#3b5998", fg="white",
                   command=lambda: info("Rentals", "Displaying rental list")).pack(anchor="w", pady=5)
