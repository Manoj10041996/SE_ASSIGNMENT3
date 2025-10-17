import tkinter
from dashboard.utils import clear_frame, info

def list_item(frame):
    clear_frame(frame)
    f = tkinter.Frame(frame, bg="white")
    f.pack(anchor="w", padx=60, pady=30, fill="both")

    tkinter.Label(f, text="List New Item", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
    tkinter.Label(f, text="Item Name:", bg="white").pack(anchor="w")
    name = tkinter.Entry(f, width=40)
    name.pack(anchor="w", pady=2)
    tkinter.Label(f, text="Price per Day ($):", bg="white").pack(anchor="w")
    price = tkinter.Entry(f, width=20)
    price.pack(anchor="w", pady=2)

    tkinter.Button(f, text="Save Item", bg="#3b5998", fg="white",
                   command=lambda: info("Item", f"Item '{name.get()}' added successfully")).pack(anchor="w", pady=10)
