# modules/navigation.py
import tkinter as tk
from sample_modules.pages.home_page import show_home
from sample_modules.pages.access_page import show_access
from sample_modules.pages.discover_page import show_discover
from sample_modules.pages.decide_page import show_decide
from sample_modules.pages.pay_page import show_pay
from sample_modules.pages.return_page import show_return
from sample_modules.pages.admin_page import show_admin

def create_nav_buttons(nav_bar, sidebar_frame, main_frame, selected_item):
    
    def create_nav_button(name, command):
        
        return tk.Button(
            nav_bar, text=name, bg="#003366", fg="white",
            relief="flat", font=("Arial", 10, "bold"),
            padx=14, pady=4, cursor="hand2", command=command
        )

    # Attach navigation buttons in order
    create_nav_button("Home", lambda: show_home(sidebar_frame, main_frame)).pack(side="left", padx=6, pady=5)
    create_nav_button("Access", lambda: show_access(sidebar_frame, main_frame)).pack(side="left", padx=6)
    create_nav_button("Discover", lambda: show_discover(sidebar_frame, main_frame, selected_item)).pack(side="left", padx=6)
    create_nav_button("Decide", lambda: show_decide(sidebar_frame, main_frame, selected_item)).pack(side="left", padx=6)
    create_nav_button("Pay", lambda: show_pay(sidebar_frame, main_frame)).pack(side="left", padx=6)
    create_nav_button("Return / Feedback", lambda: show_return(sidebar_frame, main_frame)).pack(side="left", padx=6)
    create_nav_button("Admin", lambda: show_admin(sidebar_frame, main_frame)).pack(side="left", padx=6)
