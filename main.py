import customtkinter as ctk

from ui.dashboard import Dashboard

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

root = ctk.CTk()

root.title("Habit & Mood Tracker")
root.geometry("900x850")
root.minsize(800, 700)

Dashboard(root)

root.mainloop()