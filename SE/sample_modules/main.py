# main.py
from sample_modules.base_window import create_main_window
from sample_modules.navigation import create_nav_buttons
from sample_modules.pages.home_page import show_home

def main():
    
    # ---------- Initialize Base Layout ----------
    root, nav_bar, content_frame, sidebar_frame, main_frame, selected_item = create_main_window()

    # ---------- Create Navigation Buttons ----------
    create_nav_buttons(nav_bar, sidebar_frame, main_frame, selected_item)

    # ---------- Default Page on Launch ----------
    show_home(sidebar_frame, main_frame)

    # ---------- Start the Application ----------
    root.mainloop()


if __name__ == "__main__":
    main()
