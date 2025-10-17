# improved_dashboard.py
# Dashboard using only tkinter core widgets (as per class notes)

import tkinter
from tkinter import messagebox

class MyDashboard:
    def __init__(self):
        # --- Main window setup ---
        self.main_window = tkinter.Tk()
        self.main_window.title("Peer-to-Peer Rental Hub – Dashboard")
        self.main_window.geometry("900x550")
        self.main_window.configure(bg="#ececec")

        # --- Menu bar (top major categories) ---
        self.menubar = tkinter.Menu(self.main_window)

        # File menu (basic system functions)
        file_menu = tkinter.Menu(self.menubar, tearoff=0)
        file_menu.add_command(label="Home", command=self.show_home)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.main_window.destroy)
        self.menubar.add_cascade(label="File", menu=file_menu)

        # Help menu
        help_menu = tkinter.Menu(self.menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        self.menubar.add_cascade(label="Help", menu=help_menu)

        self.main_window.config(menu=self.menubar)

        # --- Header frame ---
        self.header_frame = tkinter.Frame(self.main_window, bg="#3b5998", height=60)
        self.header_frame.pack(fill="x")

        self.header_label = tkinter.Label(
            self.header_frame,
            text="Peer-to-Peer Rental Hub",
            bg="#3b5998",
            fg="white",
            font=("Arial", 18, "bold")
        )
        self.header_label.pack(pady=10)

        # --- Body frame split into navigation + content ---
        self.body_frame = tkinter.Frame(self.main_window, bg="#ececec")
        self.body_frame.pack(fill="both", expand=True)

        # Left navigation frame
        self.nav_frame = tkinter.Frame(
            self.body_frame, bg="#d9d9d9", width=200, relief="ridge", borderwidth=2
        )
        self.nav_frame.pack(side="left", fill="y", padx=10, pady=10)

        # Title label
        nav_title = tkinter.Label(
            self.nav_frame, text="Main Menu", bg="#b0b0b0", font=("Arial", 12, "bold")
        )
        nav_title.pack(fill="x", pady=5)

        # --- Navigation buttons (grouped logically) ---
        self.add_nav_button("Users", self.show_users)
        self.add_nav_button("Items", self.show_items)
        self.add_nav_button("Rentals", self.show_rentals)
        self.add_nav_button("Payments", self.show_payments)
        self.add_nav_button("Feedback", self.show_feedback)
        tkinter.Label(self.nav_frame, bg="#d9d9d9").pack(pady=5)  # spacing
        self.add_nav_button("Exit", self.main_window.destroy)

        # --- Main content frame ---
        self.content_frame = tkinter.Frame(
            self.body_frame, bg="white", relief="sunken", borderwidth=2
        )
        self.content_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        # Welcome label
        self.main_label = tkinter.Label(
            self.content_frame,
            text="Welcome to the Peer-to-Peer Rental Hub!",
            font=("Arial", 14, "bold"),
            fg="#333",
            bg="white"
        )
        self.main_label.pack(pady=150)

        # --- Footer ---
        footer = tkinter.Label(
            self.main_window,
            text="© 2025 Nova Software Labs | All Rights Reserved",
            bg="#b0b0b0",
            font=("Arial", 9)
        )
        footer.pack(side="bottom", fill="x")

        tkinter.mainloop()

    # --- Helper to create nav buttons ---
    def add_nav_button(self, text, command):
        btn = tkinter.Button(
            self.nav_frame,
            text=text,
            width=20,
            pady=5,
            relief="raised",
            bg="white",
            font=("Arial", 10)
        )
        btn.config(command=command)
        btn.pack(pady=4)

    # --- Section displays (placeholders) ---
    def show_home(self):
        messagebox.showinfo("Dashboard", "Back to Home Dashboard")

    def show_users(self):
        self.show_message("Users Section", "Manage Users – Register, Login, Edit Profiles")

    def show_items(self):
        self.show_message("Items Section", "List and Browse Available Items")

    def show_rentals(self):
        self.show_message("Rentals Section", "Handle Rental Requests and Returns")

    def show_payments(self):
        self.show_message("Payments Section", "Make or Manage Payments")

    def show_feedback(self):
        self.show_message("Feedback Section", "Leave or Read Reviews")

    def show_about(self):
        messagebox.showinfo(
            "About",
            "Peer-to-Peer Rental Hub\nCreated using Tkinter GUI (Chapter 13 Notes)\nDeveloped by Manoj Kumar Yendluri"
        )

    def show_message(self, title, msg):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        tkinter.Label(
            self.content_frame, text=title, font=("Arial", 14, "bold"), bg="white"
        ).pack(pady=10)
        tkinter.Label(
            self.content_frame, text=msg, font=("Arial", 11), bg="white"
        ).pack(pady=5)


# Run the dashboard
if __name__ == "__main__":
    MyDashboard()
