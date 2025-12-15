import tkinter as tk
from tkinter import messagebox, simpledialog
import sqlite3

class StudentDashboard(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f5f5f5")
        self.controller = controller
        self.username = None
        self.user_id = None

        tk.Label(self, text="Dashboard", font=("Times New Romans", 24, "bold"), bg="#32daff").pack(pady=20)

        self.info_label = tk.Label(self, text="", bg="#11b830", font=("Helvetica", 14))
        self.info_label.pack(pady=10)

        # Buttons
        tk.Button(self, text="view room No",font = ("Times New Romans",20),bg="#b1e8cd", command=self.view_allocation).pack(pady=5)
        tk.Button(self, text="view room fee",font=("Times New Romans",20), bg="#b1e8cd",command=self.view_room_fee).pack(pady=5)
        tk.Button(self, text="make payment",font=("Times New Romans",20),bg="#b1e8cd" ,command=self.make_payment).pack(pady=5)
        tk.Button(self, text="check balance",font=("Times New Romans",20),bg="#b1e8cd", command=self.view_balance).pack(pady=5)
        tk.Button(self, text="logout", font=("Times New Romans",15,"italic"), bg="#32876f",cursor="hand2",command=lambda: controller.show_frame("LoginPage")).pack(pady=30)

    def load_student(self, username):
        """Load student info from DB when they log in"""
        self.username = username
        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute("SELECT user_id FROM Users WHERE username=? AND role='student'", (username,))
        result = cursor.fetchone()
        conn.close()
        if result:
            self.user_id = result[0]
            self.info_label.config(text=f"Welcome, {username}! to Micheal First Hostels ",bg="#32daff",font=("Trebuchest MS",40,"italic"))
        else:
            messagebox.showerror("Error", "Student not found in database.")

    def view_allocation(self):
        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute("""
            SELECT R.room_number
            FROM Allocations A
            JOIN Rooms R ON A.room_id = R.room_id
            WHERE A.student_id=?
        """, (self.user_id,))
        result = cursor.fetchone()
        conn.close()
        if result:
            messagebox.showinfo("Room Allocated", f"Your room is: {result[0]}")
        else:
            messagebox.showwarning("Not Found", "No room allocation found.")

    def view_room_fee(self):
        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute("""
            SELECT R.rent_fee
            FROM Allocations A
            JOIN Rooms R ON A.room_id = R.room_id
            WHERE A.student_id=?
        """, (self.user_id,))
        result = cursor.fetchone()
        conn.close()
        if result:
            messagebox.showinfo("Room Fee", f"Your monthly room fee is UGX {result[0]}")
        else:
            messagebox.showerror("Error", "Room fee not set or no allocation found.")

    def make_payment(self):
        amount = simpledialog.askstring("Payment", "Enter payment amount:")
        if amount and amount.isdigit():
            conn = sqlite3.connect("hostel.db")
            cursor = conn.cursor()
            # Finding allocated room
            cursor.execute("SELECT room_id FROM Allocations WHERE student_id=?", (self.user_id,))
            room = cursor.fetchone()
            if not room:
                messagebox.showerror("Error", "No room allocation found.")
                conn.close()
                return
            room_id = room[0]
            cursor.execute("INSERT INTO Payments (student_id, room_id, amount_paid) VALUES (?, ?, ?)",
                           (self.user_id, room_id, int(amount)))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", f"Payment of UGX {amount} recorded.")
        else:
            messagebox.showwarning("Invalid", "Please enter a valid amount.")

    def view_balance(self):
        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute("""
            SELECT R.rent_fee, IFNULL(SUM(P.amount_paid),0)
            FROM Allocations A
            JOIN Rooms R ON A.room_id = R.room_id
            LEFT JOIN Payments P ON A.student_id = P.student_id AND A.room_id = P.room_id
            WHERE A.student_id=?
            GROUP BY R.rent_fee
        """, (self.user_id,))
        result = cursor.fetchone()
        conn.close()
        if result:
            rent, total_paid = result
            balance = rent - total_paid
            messagebox.showinfo("Balance", f"Room Fee: UGX {rent}\nPaid: UGX {total_paid}\nRemaining Balance: UGX {balance}")
        else:
            messagebox.showerror("Error", "No allocation or rent fee found.")
