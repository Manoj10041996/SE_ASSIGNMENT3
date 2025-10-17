# File: dashboard/screens/user_form.py
import tkinter as tk
from tkinter import messagebox

class UserForm(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="white")
        self.pack(fill="both", expand=True)

        tk.Label(self, text="User Registration Form",
                 font=("Arial", 16, "bold"), bg="#ffffff", fg="#1f4e79").pack(pady=10)

        form_frame = tk.Frame(self, bg="white")
        form_frame.pack(pady=10)

        # Input fields
        tk.Label(form_frame, text="Name:", bg="white").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.name = tk.Entry(form_frame, width=30)
        self.name.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Email:", bg="white").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.email = tk.Entry(form_frame, width=30)
        self.email.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Phone:", bg="white").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.phone = tk.Entry(form_frame, width=30)
        self.phone.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Password:", bg="white").grid(row=3, column=0, sticky="e", padx=5, pady=5)
        self.password = tk.Entry(form_frame, show="*", width=30)
        self.password.grid(row=3, column=1, padx=5, pady=5)

        # Buttons
        tk.Button(self, text="Register", bg="#1f4e79", fg="white", width=12, command=self.submit_form).pack(pady=10)
        tk.Button(self, text="Back", bg="lightgray", width=10, command=self.back_to_dashboard).pack()

    def submit_form(self):
        name, email, phone = self.name.get(), self.email.get(), self.phone.get()
        messagebox.showinfo("Success", f"User {name} registered successfully!")

    def back_to_dashboard(self):
        self.destroy()
