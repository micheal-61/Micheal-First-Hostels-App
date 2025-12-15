import tkinter as tk
from login_page import LoginPage
from registration_page import RegistrationPage
from manager_dashboard import ManagerDashboard
from student_dashboard import StudentDashboard
from init_db import init_db
import os
import csv
import sqlite3

class MichealFirstHostelsManagementApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Micheal First Hostels Management System")
        self.configure(bg="gold")
        self.geometry("600x600")

        # Initializing the database
        init_db()

        # Creating container to hold all frames
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        # Dictionary to hold frames
        self.frames = {}

        # Initializing all pages and store them in the dictionary
        for F in (LoginPage, RegistrationPage, ManagerDashboard, StudentDashboard):
            frame = F(parent=container, controller=self)
            self.frames[F.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # Showing the login page first
        self.show_frame("LoginPage")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()

if __name__ == "__main__":
    app = MichealFirstHostelsManagementApp()
    app.mainloop()
