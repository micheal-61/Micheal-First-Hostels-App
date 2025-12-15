import tkinter as tk
from tkinter import messagebox, simpledialog
import sqlite3
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

class RegistrationPage(tk.Frame):
    def __init__(self, parent=None, controller=None):
        super().__init__(parent, bg="#f5f5f5")
        self.controller = controller

        tk.Label(self, text="Grab opportunity and register for Micheal First Hostels", font=("Times New Romans", 24, "italic"), bg="#1c7bbe").grid(row=0, column=0, columnspan=2, pady=20)

        # Form frame
        form = tk.Frame(self, bg="#32879e")
        form.grid(row=1, column=0, columnspan=2, pady=10)

        tk.Label(form, text="Full Name:", font=("Times New Romans",20),bg="#32879e").grid(row=0, column=0, pady=5, sticky="e")
        self.name_entry = tk.Entry(form)
        self.name_entry.grid(row=0, column=1, pady=5)

        tk.Label(form, text="Username:",font=("Times New Romans",20),bg="#32879e").grid(row=1, column=0, pady=5, sticky="e")
        self.username_entry = tk.Entry(form)
        self.username_entry.grid(row=1, column=1, pady=5)
        #tk.Label(form, text="Next of Kin",bg="#3f4d45").grid()

        tk.Label(form, text="Next of kin", font=("Times New Romans",20),bg="#32879e").grid(row=2, column=0, pady=5, sticky="e")
        self.next_kin_entry = tk.Entry(form)
        self.next_kin_entry.grid(row=2, column=1, pady=5)
        #next of kin contact
        tk.Label(form,text="Next of kin contact",font=("Times New Romans",20),bg = "#32879e").grid(row=3,column=0,pady=5,sticky="e")
        self.next_kin_contact_entry = tk.Entry(form)
        self.next_kin_contact_entry.grid(row=3,column=1,pady=5,sticky="e")
        #ID number
        tk.Label(form,text="next of kin NIN", font=("Times New Romans",20),bg="#32879e").grid(row=4,column=0,sticky="e")
        self.NIN_entry = tk.Entry(form)
        self.NIN_entry.grid(row=4,column=1,sticky="w")
        #user contacts
        tk.Label(form,text="user NIN",font=("Times New Romans",20),bg="#32879e").grid(row=5,column=0,sticky="e")
        self.user_NIN_entry = tk.Entry(form)
        self.user_NIN_entry.grid(row=5,column=1,sticky="w")
        tk.Label(form, text = "user phone number",font=("Times New Romans",20),bg="#32879e").grid(row=6,column=0,sticky="e")
        self.user_contact_entry = tk.Entry(form)
        self.user_contact_entry.grid(row=6,column=1,sticky="w")
        #password
        tk.Label(form,text="Password",font=("Times New Romans",20),bg="#32879e").grid(row=7,column=0,sticky="e")
        self.password_entry = tk.Entry(form, show="*")
        self.password_entry.grid(row=7,column=1,sticky="w")


        tk.Label(form, text="Confirm Password:", font=("Times New Romans",20),bg="#32879e").grid(row=8, column=0, pady=5, sticky="e")
        self.confirm_password_entry = tk.Entry(form, show="*")
        self.confirm_password_entry.grid(row=8, column=1, pady=5)

        tk.Label(form, text="Email",font=("Times New Romans",20), bg="#32879e").grid(row=9, column=0, pady=5, sticky="e")
        self.email_entry = tk.Entry(form)
        self.email_entry.grid(row=9, column=1, pady=5)

        tk.Label(form, text="role:",font=("Times New Romans",20) ,bg="#32879e").grid(row=10, column=0, sticky='e')
        self.role_var = tk.StringVar(value="student")
        tk.OptionMenu(form, self.role_var, "student").grid(row=10, column=1, pady=5)

        # Buttons
        tk.Button(self, text="register", command=self.register_user).grid(row=11, column=0, columnspan=2, pady=10)
        if controller:
            tk.Button(self, text="Back to Login", command=lambda: controller.show_frame("LoginPage")).grid(row=12, column=0, columnspan=2, pady=10)

    def clear_form(self):
        """Clear all entry fields after registration"""
        self.name_entry.delete(0, tk.END)
        self.username_entry.delete(0, tk.END)
        self.next_kin_contact_entry.delete(0,tk.END)
        self.next_kin_entry.delete(0,tk.END)
        self.user_contact_entry.delete(0,tk.END)
        self.user_NIN_entry.delete(0,tk.END)
        self.NIN_entry.delete(0,tk.END)
        self.password_entry.delete(0, tk.END)
        self.confirm_password_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.role_var.set("student")

    def register_user(self):
        name = self.name_entry.get()
        username = self.username_entry.get()
        next_kin = self.next_kin_entry.get()
        user_NIN = self.user_NIN_entry.get()
        next_of_kin_contact = self.next_kin_contact_entry.get()
        user_contact = self.user_contact_entry.get()
        NIN_entry = self.NIN_entry.get()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        email = self.email_entry.get()
        role = self.role_var.get()

        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match!")
            return

        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()

        try:
            if role == "manager":
                 #Force manager credentials
                fixed_username = "Micheal"
                fixed_password = "!Micheal#41"
                cursor.execute(
                    "INSERT INTO Users(name,username,email,password,role) VALUES(?,?,?,?,?)",
                    (name, fixed_username, email, hash_password(fixed_password), "manager")
                )
                messagebox.showinfo("Success", "Manager account created with fixed credentials:\nUsername: Micheal\nPassword: !Micheal#41")
            else:
                #student registration
                if name and username and password and email:
                    cursor.execute(
                        "INSERT INTO Users(name,username,email,password,role) VALUES(?,?,?,?,?)",
                        (name, username, email, hash_password(password), "student")
                    )
                    messagebox.showinfo("Success", "Student registration successful!")
                else:
                    messagebox.showwarning("Missing Info", "All fields must be filled")

            conn.commit()
            self.clear_form()  # Clear form after successful registration
            if self.controller:
                self.controller.show_frame("LoginPage")

        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Username or email already exists")
        finally:
            conn.close()

    def forgot_password(self):
        email = simpledialog.askstring("Password Recovery", "Enter your recovery email:")
        if not email:
            return
        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Users WHERE email=?", (email,))
        result = cursor.fetchone()
        conn.close()
        if result:
            messagebox.showinfo("Password Recovery", f"Your password hash is {result[4]}")
        else:
            messagebox.showerror("Error", "No matching email found")
