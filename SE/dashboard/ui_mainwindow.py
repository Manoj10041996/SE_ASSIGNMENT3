# dashboard/ui_mainwindow.py
import tkinter
from dashboard.ui_navpanel import NavPanel
from dashboard.ui_content import ContentArea
from dashboard.utils import info

# Import all screen modules from the screens subpackage
import dashboard.screens.user_screens as user_screens
import dashboard.screens.item_screens as item_screens
import dashboard.screens.rental_screens as rental_screens
import dashboard.screens.payment_screens as payment_screens
import dashboard.screens.feedback_screens as feedback_screens


class MainWindow:
    def __init__(self):
        self.root = tkinter.Tk()
        self.root.title("Peer-to-Peer Rental Hub – Dashboard")
        self.root.geometry("950x600")
        self.root.configure(bg="#ececec")

        # ----- MENU BAR -----
        menubar = tkinter.Menu(self.root)

        file_menu = tkinter.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Home", command=self.show_home)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.destroy)
        menubar.add_cascade(label="File", menu=file_menu)

        user_menu = tkinter.Menu(menubar, tearoff=0)
        user_menu.add_command(label="Manage Users", command=lambda: user_screens.login(self.content.frame))
        menubar.add_cascade(label="User", menu=user_menu)

        item_menu = tkinter.Menu(menubar, tearoff=0)
        item_menu.add_command(label="Manage Items", command=lambda: item_screens.list_item(self.content.frame))
        menubar.add_cascade(label="Item", menu=item_menu)

        payment_menu = tkinter.Menu(menubar, tearoff=0)
        payment_menu.add_command(label="Make Payment", command=lambda: payment_screens.make_payment(self.content.frame))
        menubar.add_cascade(label="Payment", menu=payment_menu)

        help_menu = tkinter.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=lambda: info("About", "Peer-to-Peer Rental Hub\nVersion 1.0"))
        menubar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menubar)

        # ----- HEADER -----
        tkinter.Label(
            self.root,
            text="Peer-to-Peer Rental Hub Dashboard",
            bg="#3b5998",
            fg="white",
            font=("Arial", 18, "bold"),
            pady=6
        ).pack(fill="x")

        # ----- BODY -----
        body = tkinter.Frame(self.root, bg="#ececec")
        body.pack(fill="both", expand=True)

        self.content = ContentArea(body)

        callbacks = [
            ("Users", lambda: user_screens.login(self.content.frame)),
            ("Items", lambda: item_screens.list_item(self.content.frame)),
            ("Rentals", lambda: rental_screens.manage(self.content.frame)),
            ("Payments", lambda: payment_screens.make_payment(self.content.frame)),
            ("Feedback", lambda: feedback_screens.submit(self.content.frame)),
            ("Exit", self.root.destroy)
        ]
        self.nav = NavPanel(body, callbacks)

        # ----- FOOTER -----
        tkinter.Label(
            self.root,
            text="© 2025 Peer-to-Peer Rental Hub – Sprint 1 MVP",
            bg="#b0b0b0",
            font=("Arial", 9)
        ).pack(side="bottom", fill="x")

        self.show_home()
        self.root.mainloop()

    def show_home(self):
        self.content.show_home()
