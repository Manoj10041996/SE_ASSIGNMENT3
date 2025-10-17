# base_window.py
import tkinter as tk

def create_main_window():
    
    # ---------- Base Window ----------
    root = tk.Tk()
    root.title("Peer-to-Peer Rental Hub Dashboard")
    root.geometry("1050x650")
    root.configure(bg="#f4f6fa")

    # Shared variable across modules
    selected_item = tk.StringVar()

    # ---------- Header ----------
    header = tk.Frame(root, bg="#003366")
    header.pack(fill="x")
    tk.Label(
        header, text="Peer-to-Peer Rental Hub",
        font=("Arial", 20, "bold"), bg="#003366", fg="white"
    ).pack(pady=(10, 2))
    tk.Label(
        header, text="(Logo + Company Name)",
        font=("Arial", 10), bg="#003366", fg="white"
    ).pack(pady=(0, 10))

    # ---------- Navigation Bar ----------
    nav_bar = tk.Frame(root, bg="#e8ecf1")
    nav_bar.pack(fill="x", pady=(0, 5))

    # ---------- Main Layout Frames ----------
    content_frame = tk.Frame(root, bg="#f4f6fa")
    content_frame.pack(fill="both", expand=True, padx=20, pady=(10, 5))

    sidebar_frame = tk.Frame(content_frame, bg="#edf1f6", bd=2, relief="groove")
    sidebar_frame.pack(side="left", fill="y", padx=(0, 15), pady=5)

    main_frame = tk.Frame(content_frame, bg="white", bd=2, relief="groove")
    main_frame.pack(side="left", fill="both", expand=True, pady=5)

    # ---------- Footer ----------
    footer = tk.Label(
        root,
        text="© 2025 Peer-to-Peer Rental Hub – Sprint 1 MVP",
        bg="#e8ecf1", font=("Arial", 10)
    )
    footer.pack(fill="x", pady=(5, 0))

    # ---------- Return key components ----------
    return root, nav_bar, content_frame, sidebar_frame, main_frame, selected_item
