import tkinter

class NavPanel:
    def __init__(self, parent, callbacks):
        self.frame = tkinter.Frame(parent, bg="#d9d9d9", width=200, relief="ridge", borderwidth=2)
        self.frame.pack(side="left", fill="y", padx=10, pady=10)

        tkinter.Label(self.frame, text="Main Menu",
                      bg="#b0b0b0", font=("Arial", 12, "bold")).pack(fill="x", pady=5)

        for text, cmd in callbacks:
            tkinter.Button(self.frame, text=text, command=cmd,
                           width=20, pady=5, bg="white").pack(pady=4)
