import tkinter as tk
from tkinter import ttk, messagebox

# ---------------- Base Window ----------------
root = tk.Tk()
root.title("Peer-to-Peer Rental Hub Dashboard")
root.geometry("1050x650")
root.configure(bg="#f4f6fa")

selected_item = tk.StringVar()

# ---------------- Header ----------------
header = tk.Frame(root, bg="#003366")
header.pack(fill="x")
tk.Label(header, text="Peer-to-Peer Rental Hub", font=("Arial", 20, "bold"), bg="#003366", fg="white").pack(pady=(10, 2))
tk.Label(header, text="(Logo + Company Name)", font=("Arial", 10), bg="#003366", fg="white").pack(pady=(0, 10))

# ---------------- Navigation Bar ----------------
nav_bar = tk.Frame(root, bg="#e8ecf1")
nav_bar.pack(fill="x", pady=(0, 5))

def create_nav_button(name, command):
    return tk.Button(nav_bar, text=name, bg="#003366", fg="white", relief="flat",
                     font=("Arial", 10, "bold"), padx=14, pady=4, cursor="hand2", command=command)

# ---------------- Main Layout Frames ----------------
content_frame = tk.Frame(root, bg="#f4f6fa")
content_frame.pack(fill="both", expand=True, padx=20, pady=(10, 5))

sidebar_frame = tk.Frame(content_frame, bg="#edf1f6", bd=2, relief="groove")
sidebar_frame.pack(side="left", fill="y", padx=(0, 15), pady=5)

main_frame = tk.Frame(content_frame, bg="white", bd=2, relief="groove")
main_frame.pack(side="left", fill="both", expand=True, pady=5)

footer = tk.Label(root, text="© 2025 Peer-to-Peer Rental Hub – Sprint 1 MVP", bg="#e8ecf1", font=("Arial", 10))
footer.pack(fill="x", pady=(5, 0))

# ---------------- Utility Functions ----------------
def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()

def popup(msg):
    messagebox.showinfo("Message", msg)

# ----------------- Module Pages -----------------
def show_home():
    clear_frame(sidebar_frame)
    clear_frame(main_frame)
    tk.Label(sidebar_frame, text="Navigation", bg="#edf1f6", font=("Arial", 13, "bold")).pack(pady=10)
    tk.Button(sidebar_frame, text="Welcome", width=20, command=show_home).pack(pady=3)

    tk.Label(main_frame, text="Welcome to Peer-to-Peer Rental Hub", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
    tk.Label(main_frame, text="Rent and share items securely between verified users.",
             bg="white", font=("Arial", 12)).pack(pady=5)

def show_access():
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    def login_page():
        clear_frame(main_frame)
        tk.Label(main_frame, text="Login", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
        tk.Label(main_frame, text="Email:", bg="white").pack()
        email = tk.Entry(main_frame, width=40); email.pack()
        tk.Label(main_frame, text="Password:", bg="white").pack()
        pwd = tk.Entry(main_frame, width=40, show="*"); pwd.pack()
        tk.Button(main_frame, text="Login", bg="#003366", fg="white", command=lambda: popup(f"Login Successful for {email.get()}")).pack(pady=10)

    def register_page():
        clear_frame(main_frame)
        tk.Label(main_frame, text="Register", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
        tk.Label(main_frame, text="Full Name:", bg="white").pack()
        name = tk.Entry(main_frame, width=40); name.pack()
        tk.Label(main_frame, text="Email:", bg="white").pack()
        email = tk.Entry(main_frame, width=40); email.pack()
        tk.Label(main_frame, text="Password:", bg="white").pack()
        pwd = tk.Entry(main_frame, width=40, show="*"); pwd.pack()
        tk.Button(main_frame, text="Create Account", bg="#003366", fg="white",
                  command=lambda: popup(f"Welcome {name.get()}! Registration Successful.")).pack(pady=10)

    tk.Label(sidebar_frame, text="Access", bg="#edf1f6", font=("Arial", 13, "bold")).pack(pady=10)
    tk.Button(sidebar_frame, text="Login", width=20, command=login_page).pack(pady=3)
    tk.Button(sidebar_frame, text="Register", width=20, command=register_page).pack(pady=3)
    login_page()

def show_discover():
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    def browse_items():
        clear_frame(main_frame)
        tk.Label(main_frame, text="Browse Items", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
        tk.Label(main_frame, text="Select an item to explore:", bg="white").pack()
        combo = ttk.Combobox(main_frame, textvariable=selected_item, width=50,
                             values=["Canon EOS 80D – $25/day", "iPhone Tripod – $8/day",
                                     "Bosch Drill – $10/day", "GoPro Hero 11 – $30/day"])
        combo.pack(pady=8)
        tk.Button(main_frame, text="Proceed to Decide", bg="#003366", fg="white",
                  command=lambda: go_to_decide()).pack(pady=8)

    tk.Label(sidebar_frame, text="Discover", bg="#edf1f6", font=("Arial", 13, "bold")).pack(pady=10)
    tk.Button(sidebar_frame, text="Browse Items", width=20, command=browse_items).pack(pady=3)
    browse_items()

def show_decide():
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    def request_form():
        clear_frame(main_frame)
        tk.Label(main_frame, text="Request Rental", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
        tk.Label(main_frame, text="Item Name:", bg="white").pack()
        item = tk.Entry(main_frame, width=50); item.pack()
        item.insert(0, selected_item.get())
        tk.Label(main_frame, text="Start Date:", bg="white").pack()
        start = tk.Entry(main_frame, width=50); start.pack()
        tk.Label(main_frame, text="End Date:", bg="white").pack()
        end = tk.Entry(main_frame, width=50); end.pack()
        tk.Button(main_frame, text="Submit Request", bg="#003366", fg="white",
                  command=lambda: popup(f"Rental Request Submitted for {item.get()}")).pack(pady=10)

    tk.Label(sidebar_frame, text="Decide", bg="#edf1f6", font=("Arial", 13, "bold")).pack(pady=10)
    tk.Button(sidebar_frame, text="Request Rental", width=20, command=request_form).pack(pady=3)
    request_form()

def show_pay():
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    def pay_now():
        clear_frame(main_frame)
        tk.Label(main_frame, text="Make Payment", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
        tk.Label(main_frame, text="Amount:", bg="white").pack()
        amt = tk.Entry(main_frame, width=40); amt.pack()
        tk.Button(main_frame, text="Pay Now", bg="#003366", fg="white",
                  command=lambda: popup(f"Payment of ${amt.get()} Successful!")).pack(pady=10)

    tk.Label(sidebar_frame, text="Pay", bg="#edf1f6", font=("Arial", 13, "bold")).pack(pady=10)
    tk.Button(sidebar_frame, text="Make Payment", width=20, command=pay_now).pack(pady=3)
    pay_now()

def show_return():
    clear_frame(sidebar_frame)
    clear_frame(main_frame)

    def return_item():
        clear_frame(main_frame)
        tk.Label(main_frame, text="Return Item", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
        tk.Label(main_frame, text="Item Name:", bg="white").pack()
        item = tk.Entry(main_frame, width=45); item.pack()
        tk.Label(main_frame, text="Return Date:", bg="white").pack()
        date = tk.Entry(main_frame, width=45); date.pack()
        tk.Button(main_frame, text="Confirm Return", bg="#003366", fg="white",
                  command=lambda: popup(f"{item.get()} returned successfully!")).pack(pady=10)

    def feedback_form():
        clear_frame(main_frame)
        tk.Label(main_frame, text="Feedback", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
        tk.Label(main_frame, text="Write your feedback:", bg="white").pack()
        fb = tk.Text(main_frame, width=50, height=5); fb.pack(pady=5)
        tk.Button(main_frame, text="Submit Feedback", bg="#003366", fg="white",
                  command=lambda: popup("Thank you for your feedback!")).pack(pady=10)

    tk.Label(sidebar_frame, text="Return / Feedback", bg="#edf1f6", font=("Arial", 13, "bold")).pack(pady=10)
    tk.Button(sidebar_frame, text="Return Item", width=20, command=return_item).pack(pady=3)
    tk.Button(sidebar_frame, text="Feedback", width=20, command=feedback_form).pack(pady=3)
    return_item()

def show_admin():
    clear_frame(sidebar_frame)
    clear_frame(main_frame)
    tk.Label(sidebar_frame, text="Admin", bg="#edf1f6", font=("Arial", 13, "bold")).pack(pady=10)
    tk.Button(sidebar_frame, text="Reports", width=20, command=show_admin).pack(pady=3)
    tk.Label(main_frame, text="Admin Reports", bg="white", font=("Arial", 16, "bold")).pack(pady=15)
    tree = ttk.Treeview(main_frame, columns=("Metric", "Value"), show="headings", height=5)
    tree.heading("Metric", text="Metric")
    tree.heading("Value", text="Value")
    for m, v in [("Total Users", "250"), ("Active Rentals", "48"), ("Pending Requests", "12")]:
        tree.insert("", "end", values=(m, v))
    tree.pack(pady=10)

def go_to_decide():
    if selected_item.get():
        show_decide()
    else:
        popup("Please select an item first!")

# ---------------- Attach Nav Buttons ----------------
create_nav_button("Home", show_home).pack(side="left", padx=6, pady=5)
create_nav_button("Access", show_access).pack(side="left", padx=6)
create_nav_button("Discover", show_discover).pack(side="left", padx=6)
create_nav_button("Decide", show_decide).pack(side="left", padx=6)
create_nav_button("Pay", show_pay).pack(side="left", padx=6)
create_nav_button("Return / Feedback", show_return).pack(side="left", padx=6)
create_nav_button("Admin", show_admin).pack(side="left", padx=6)

# ---------------- Start ----------------
show_home()
root.mainloop()
