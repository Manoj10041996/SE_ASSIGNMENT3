import tkinter
from dashboard.utils import clear_frame

class ContentArea:
    def __init__(self, parent):
        self.frame = tkinter.Frame(parent, bg="white", relief="sunken", borderwidth=2)
        self.frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

    def show_home(self):
        clear_frame(self.frame)

        # Create Home Dashboard layout
        f = tkinter.Frame(self.frame, bg="white")
        f.pack(anchor="center", expand=True)

        tkinter.Label(
            f,
            text="Home Dashboard",
            font=("Arial", 18, "bold"),
            fg="black",
            bg="white"
        ).pack(anchor="center", pady=10)

        tkinter.Label(
            f,
            text="Select an option from menu or navigation.",
            font=("Arial", 12),
            fg="brown",
            bg="white"
        ).pack(anchor="center", pady=5)
