import tkinter as tk
from tkinter import messagebox
import sqlite3
import hashlib#this is to hash the password

def hash_password(password: str) -> str:
    
    return hashlib.sha256(password.encode()).hexdigest()

class LoginPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#f5f5f5")
        #centering the page
        self.grid_columnconfigure(0,weight=1)
        self.grid_columnconfigure(1,weight=1)
        self.grid_rowconfigure(0,weight=1)
        self.grid_rowconfigure(6,weight=1)
        

        # Title
        tk.Label(self, text="welcome to Micheal First Hostels",font=('Times New Romans', 50, "italic"), bg="#e8f0fe").grid(row=0, column=0, columnspan=2, pady=10)

        # Username entry widget
        tk.Label(self, text="Username:", font=("Times New Romans", 22), bg='#b0bec5').grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.username_entry = tk.Entry(self, width=25,bg="#1997d5")
        self.username_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")

        # Password row
        tk.Label(self, text="Password:", font=("Times New Romans", 22), bg='#b0bec5').grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.password_entry = tk.Entry(self, width=25,bg="#1997d5", show="*")
        self.password_entry.grid(row=2, column=1, padx=10, pady=5, sticky="w")

        # Buttons row
        tk.Button(self, text="Admin Login", command=self.login_manager).grid(row=3, column=0, columnspan=2, pady=5)
        tk.Button(self, text="Student Login", command=self.login_student).grid(row=4, column=0, columnspan=2, pady=5)
        tk.Button(self, text="Create Account", font=("Times New Romans",16,"underline"), bg="blue",command=lambda: controller.show_frame("RegistrationPage"), cursor="hand2").grid(row=5, column=0, columnspan=2, pady=5)
    def login_manager(self):
        """Login for manager with fixed credentials Micheal / !Micheal#41"""
        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute(
        "SELECT * FROM Users WHERE username=? AND password=? AND role='manager'",
        (self.username_entry.get(), hash_password(self.password_entry.get()))
    )
        manager = cursor.fetchone()
        conn.close()

        if manager:#if row is found
            self.controller.show_frame("ManagerDashboard")
        else:
            messagebox.showerror("Login Failed", "Invalid manager username or password")


    def login_student(self):
        """Login for student accounts created via registration"""
        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM Users WHERE username=? AND password=? AND role='student'",
            (self.username_entry.get(), hash_password(self.password_entry.get()))
        )
        student = cursor.fetchone()
        conn.close()

        if student:
            # student[2] is username (schema: id, name, username, email, password, role)
            self.controller.frames["StudentDashboard"].load_student(student[2])
            self.controller.show_frame("StudentDashboard")
        else:
            messagebox.showerror("Login Failed", "Invalid student username or password")
