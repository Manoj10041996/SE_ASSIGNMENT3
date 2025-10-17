# final_dashboard.py
# Peer-to-Peer Rental Hub – Dashboard (Tkinter)
# Author: Manoj Kumar Yendluri
# Course: MCIS 6153 Software Engineering – Fall 2025

import tkinter
from tkinter import messagebox


class FullDashboard:
    def __init__(self):
        # ---- Main Window ----
        self.main = tkinter.Tk()
        self.main.title("Peer-to-Peer Rental Hub – Dashboard")
        self.main.geometry("950x600")
        self.main.configure(bg="#ececec")

        # ---- Menu Bar ----
        self.menubar = tkinter.Menu(self.main)

        # File menu
        file_menu = tkinter.Menu(self.menubar, tearoff=0)
        file_menu.add_command(label="Dashboard Home", command=self.show_home)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.main.destroy)
        self.menubar.add_cascade(label="File", menu=file_menu)

        # User menu
        user_menu = tkinter.Menu(self.menubar, tearoff=0)
        user_menu.add_command(label="Login", command=self.show_user_login)
        user_menu.add_command(label="Register", command=self.show_user_register)
        user_menu.add_command(label="Edit Profile", command=self.show_edit_profile)
        self.menubar.add_cascade(label="User", menu=user_menu)

        # Item menu
        item_menu = tkinter.Menu(self.menubar, tearoff=0)
        item_menu.add_command(label="List Item", command=self.show_item_list)
        item_menu.add_command(label="Search Item", command=self.show_item_search)
        self.menubar.add_cascade(label="Item", menu=item_menu)

        # Payment menu
        pay_menu = tkinter.Menu(self.menubar, tearoff=0)
        pay_menu.add_command(label="Make Payment", command=self.show_payment_form)
        pay_menu.add_command(label="Refund", command=self.show_refund_form)
        self.menubar.add_cascade(label="Payment", menu=pay_menu)

        # Help
        help_menu = tkinter.Menu(self.menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        self.menubar.add_cascade(label="Help", menu=help_menu)

        self.main.config(menu=self.menubar)

        # ---- Header ----
        header = tkinter.Label(self.main,
                               text="Peer-to-Peer Rental Hub Dashboard",
                               bg="#3b5998", fg="white",
                               font=("Arial", 18, "bold"))
        header.pack(fill="x")

        # ---- Body Frame ----
        body = tkinter.Frame(self.main, bg="#ececec")
        body.pack(fill="both", expand=True)

        # Navigation Frame (Left)
        self.nav = tkinter.Frame(body, bg="#d9d9d9", width=200,
                                 relief="ridge", borderwidth=2)
        self.nav.pack(side="left", fill="y", padx=10, pady=10)

        tkinter.Label(self.nav, text="Main Menu",
                      bg="#b0b0b0", font=("Arial", 12, "bold")).pack(fill="x", pady=5)

        # Navigation Buttons
        self.add_nav_button("Users", self.show_user_login)
        self.add_nav_button("Items", self.show_item_list)
        self.add_nav_button("Rentals", self.show_rental_screen)
        self.add_nav_button("Payments", self.show_payment_form)
        self.add_nav_button("Feedback", self.show_feedback_form)
        self.add_nav_button("Exit", self.main.destroy)

        # Content Frame (Right)
        self.content = tkinter.Frame(body, bg="white",
                                     relief="sunken", borderwidth=2)
        self.content.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        self.home_label = tkinter.Label(self.content,
                                        text="Welcome to the Peer-to-Peer Rental Hub!",
                                        font=("Arial", 16, "bold"), bg="white")
        self.home_label.pack(pady=150)

        # Footer
        footer = tkinter.Label(self.main,
                               text="© 2025 Nova Software Labs | All Rights Reserved",
                               bg="#b0b0b0", font=("Arial", 9))
        footer.pack(side="bottom", fill="x")

        self.main.mainloop()

    # ---- Helper: add nav buttons ----
    def add_nav_button(self, text, command):
        tkinter.Button(self.nav, text=text, command=command,
                       width=20, pady=5, bg="white").pack(pady=4)

    # ---- Helper: clear content ----
    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    # ---- Home Screen ----
    def show_home(self):
        self.clear_content()
        frame = tkinter.Frame(self.content, bg="white")
        frame.pack(padx=60, pady=50, anchor="w")

        tkinter.Label(frame, text="Home Dashboard",
                      font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
        tkinter.Label(frame, text="Select an option from menu or navigation.",
                      bg="white", font=("Arial", 11)).pack(anchor="w")

    # ---- User Screens ----
    def show_user_login(self):
        self.clear_content()
        frame = tkinter.Frame(self.content, bg="white")
        frame.pack(anchor="w", padx=60, pady=30, fill="both")

        tkinter.Label(frame, text="User Login", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
        tkinter.Label(frame, text="Email:", bg="white").pack(anchor="w")
        email = tkinter.Entry(frame, width=30)
        email.pack(anchor="w", pady=2)
        tkinter.Label(frame, text="Password:", bg="white").pack(anchor="w")
        password = tkinter.Entry(frame, width=30, show="*")
        password.pack(anchor="w", pady=2)
        tkinter.Button(frame, text="Login", bg="#3b5998", fg="white",
                       command=lambda: messagebox.showinfo("Login", f"Welcome, {email.get()}")).pack(anchor="w", pady=10)

    def show_user_register(self):
        self.clear_content()
        frame = tkinter.Frame(self.content, bg="white")
        frame.pack(anchor="w", padx=60, pady=30, fill="both")

        tkinter.Label(frame, text="User Registration", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
        for text in ["Name:", "Email:", "Password:"]:
            tkinter.Label(frame, text=text, bg="white").pack(anchor="w")
            show = "*" if text == "Password:" else None
            tkinter.Entry(frame, width=30, show=show).pack(anchor="w", pady=2)
        tkinter.Button(frame, text="Register", bg="#3b5998", fg="white",
                       command=lambda: messagebox.showinfo("Register", "User registered successfully")).pack(anchor="w", pady=10)

    def show_edit_profile(self):
        self.clear_content()
        frame = tkinter.Frame(self.content, bg="white")
        frame.pack(anchor="w", padx=60, pady=30)
        tkinter.Label(frame, text="Edit Profile Section",
                      font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
        tkinter.Label(frame, text="Coming soon...", bg="white").pack(anchor="w")

    # ---- Item Screens ----
    def show_item_list(self):
        self.clear_content()
        frame = tkinter.Frame(self.content, bg="white")
        frame.pack(anchor="w", padx=60, pady=30, fill="both")

        tkinter.Label(frame, text="List Your Item", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
        tkinter.Label(frame, text="Item Name:", bg="white").pack(anchor="w")
        tkinter.Entry(frame, width=40).pack(anchor="w", pady=2)
        tkinter.Label(frame, text="Price per Day:", bg="white").pack(anchor="w")
        tkinter.Entry(frame, width=20).pack(anchor="w", pady=2)
        tkinter.Button(frame, text="Save Item", bg="#3b5998", fg="white",
                       command=lambda: messagebox.showinfo("Item", "Item added successfully")).pack(anchor="w", pady=10)

    def show_item_search(self):
        self.clear_content()
        frame = tkinter.Frame(self.content, bg="white")
        frame.pack(anchor="w", padx=60, pady=30, fill="both")

        tkinter.Label(frame, text="Search Items", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
        tkinter.Entry(frame, width=40).pack(anchor="w", pady=2)
        tkinter.Button(frame, text="Search", bg="#3b5998", fg="white",
                       command=lambda: messagebox.showinfo("Search", "Search results displayed")).pack(anchor="w", pady=10)

    # ---- Rental Screen ----
    def show_rental_screen(self):
        self.clear_content()
        frame = tkinter.Frame(self.content, bg="white")
        frame.pack(anchor="w", padx=60, pady=30)
        tkinter.Label(frame, text="Rental Management",
                      font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
        tkinter.Button(frame, text="Request Rental", bg="#3b5998", fg="white").pack(anchor="w", pady=5)
        tkinter.Button(frame, text="View Rentals", bg="#3b5998", fg="white").pack(anchor="w", pady=5)

    # ---- Payment Screens ----
    def show_payment_form(self):
        self.clear_content()
        frame = tkinter.Frame(self.content, bg="white")
        frame.pack(anchor="w", padx=60, pady=30, fill="both")

        tkinter.Label(frame, text="Make Payment", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
        tkinter.Label(frame, text="Amount ($):", bg="white").pack(anchor="w")
        tkinter.Entry(frame, width=20).pack(anchor="w", pady=2)
        tkinter.Button(frame, text="Pay Now", bg="#3b5998", fg="white",
                       command=lambda: messagebox.showinfo("Payment", "Payment Successful")).pack(anchor="w", pady=10)

    def show_refund_form(self):
        self.clear_content()
        frame = tkinter.Frame(self.content, bg="white")
        frame.pack(anchor="w", padx=60, pady=30, fill="both")

        tkinter.Label(frame, text="Refund Process", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
        tkinter.Label(frame, text="Enter Rental ID:", bg="white").pack(anchor="w")
        tkinter.Entry(frame, width=20).pack(anchor="w", pady=2)
        tkinter.Button(frame, text="Refund", bg="#3b5998", fg="white",
                       command=lambda: messagebox.showinfo("Refund", "Refund Processed")).pack(anchor="w", pady=10)

    # ---- Feedback Screen ----
    def show_feedback_form(self):
        self.clear_content()
        frame = tkinter.Frame(self.content, bg="white")
        frame.pack(anchor="w", padx=60, pady=30, fill="both")

        tkinter.Label(frame, text="Submit Feedback", font=("Arial", 16, "bold"), bg="white").pack(anchor="w", pady=10)
        tkinter.Entry(frame, width=50).pack(anchor="w", pady=2)
        tkinter.Button(frame, text="Submit", bg="#3b5998", fg="white",
                       command=lambda: messagebox.showinfo("Feedback", "Feedback Submitted")).pack(anchor="w", pady=10)

    # ---- About ----
    def show_about(self):
        messagebox.showinfo("About",
                            "Tkinter Dashboard Project\nDeveloped by Manoj Kumar Yendluri\nMCIS 6153 – Fall 2025")


# ---- Run ----
if __name__ == "__main__":
    FullDashboard()
