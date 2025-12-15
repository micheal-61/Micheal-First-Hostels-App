import tkinter as tk
from tkinter import messagebox, simpledialog
import sqlite3

class ManagerDashboard(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#2a654f")
        self.controller = controller

        tk.Label(self, text="Dashboard", font=("Times New Romans", 16, "bold"), bg="gold").pack(pady=20)

        actions = [
            ("Set Rent", self.set_rent),
            ("View Payments", self.view_payments),
            ("Allocate Rooms", self.allocate_rooms),
            ("Calculate Balances", self.calculate_balance),
            ("View Number of Students", self.view_students_count),
            ("View Student Allocations", self.view_student_allocations),   
            ("Remove Student", self.remove_student),                       
            ("Logout", lambda: controller.show_frame("LoginPage"))
        ]

        for text, command in actions:
            tk.Button(self, text=text, command=command, width=30, font=("Helvetica", 12)).pack(pady=5)

    def set_rent(self):
        room_number = simpledialog.askstring("set rent fee", "room number:")
        rent = simpledialog.askstring("set rent fee", "rent amount (UGX):")
        if room_number and rent and rent.isdigit():
            conn = sqlite3.connect("hostel.db")
            cursor = conn.cursor()
            cursor.execute("UPDATE Rooms SET rent_fee=? WHERE room_number=?", (int(rent), room_number))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", f"Rent for room {room_number} set to UGX {rent}")
        else:
            messagebox.showwarning("Invalid Input", "Please enter valid room number and rent.")

    def view_payments(self):
        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute("""
            SELECT U.username, R.room_number, P.amount_paid, P.payment_date
            FROM Payments P
            JOIN Users U ON P.student_id = U.user_id
            JOIN Rooms R ON P.room_id = R.room_id
        """)
        rows = cursor.fetchall()
        conn.close()

        if rows:
            data = "\n".join([f"{u} | Room {r} | UGX {amt} | {date}" for u, r, amt, date in rows])
            messagebox.showinfo("Payments", data)
        else:
            messagebox.showinfo("Payments", "No payments recorded.")

    def allocate_rooms(self):
        username = simpledialog.askstring("allocate room", "username:")
        room_number = simpledialog.askstring("allocate room", "room number:")

        if username and room_number:
            conn = sqlite3.connect("hostel.db")
            cursor = conn.cursor()

            # Get student_id
            cursor.execute("SELECT user_id FROM Users WHERE username=? AND role='student'", (username,))
            student = cursor.fetchone()
            if not student:
                messagebox.showerror("Error", "Student not found.")
                conn.close()
                return
            student_id = student[0]

            # Get room_id and capacity
            cursor.execute("SELECT room_id, capacity FROM Rooms WHERE room_number=?", (room_number,))
            room = cursor.fetchone()
            if not room:
                messagebox.showerror("Error", "Room not found.")
                conn.close()
                return
            room_id, capacity = room

            # Count current allocations
            cursor.execute("SELECT COUNT(*) FROM Allocations WHERE room_id=?", (room_id,))
            count = cursor.fetchone()[0]

            if count >= capacity:
                messagebox.showerror("Room Full", f"Room {room_number} is already full.")
            else:
                cursor.execute("INSERT INTO Allocations (student_id, room_id) VALUES (?, ?)", (student_id, room_id))
                conn.commit()
                messagebox.showinfo("Success", f"Room {room_number} allocated to {username}")

            conn.close()
        else:
            messagebox.showwarning("Incomplete", "Both fields are required.")

    def calculate_balance(self):
        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute("""
            SELECT U.username, R.rent_fee, IFNULL(SUM(P.amount_paid),0)
            FROM Allocations A
            JOIN Users U ON A.student_id = U.user_id
            JOIN Rooms R ON A.room_id = R.room_id
            LEFT JOIN Payments P ON U.user_id = P.student_id AND R.room_id = P.room_id
            GROUP BY U.username, R.rent_fee
        """)
        rows = cursor.fetchall()
        conn.close()

        if rows:
            balances = "\n".join([f"{u}: Paid UGX {paid}, Balance UGX {rent-paid}" for u, rent, paid in rows])
            messagebox.showinfo("Balances", balances)
        else:
            messagebox.showinfo("Balances", "No allocations or payments found.")

    def view_students_count(self):
        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(DISTINCT student_id) FROM Allocations")
        count = cursor.fetchone()[0]
        conn.close()
        messagebox.showinfo("Students Count", f"Total students in hostels: {count}")

    def view_student_allocations(self):   
        conn = sqlite3.connect("hostel.db")
        cursor = conn.cursor()
        cursor.execute("""
            SELECT U.username, R.room_number
            FROM Allocations A
            JOIN Users U ON A.student_id = U.user_id
            JOIN Rooms R ON A.room_id = R.room_id
        """)
        rows = cursor.fetchall()
        conn.close()

        if rows:
            data = "\n".join([f"{u} -> Room {r}" for u, r in rows])
            messagebox.showinfo("Student Allocations", data)
        else:
            messagebox.showinfo("Student Allocations", "No students allocated to rooms.")

    def remove_student(self):   
        username = simpledialog.askstring("Remove Student", "Enter student username to remove:")
        if username:
            conn = sqlite3.connect("hostel.db")
            cursor = conn.cursor()
            cursor.execute("SELECT user_id FROM Users WHERE username=? AND role='student'", (username,))
            student = cursor.fetchone()
            if not student:
                messagebox.showerror("Error", "Student not found.")
                conn.close()
                return
            student_id = student[0]

            # Check if allocated
            cursor.execute("SELECT * FROM Allocations WHERE student_id=?", (student_id,))
            allocation = cursor.fetchone()
            if not allocation:
                messagebox.showinfo("Info", f"{username} is not allocated to any room.")
            else:
                cursor.execute("DELETE FROM Allocations WHERE student_id=?", (student_id,))
                conn.commit()
                messagebox.showinfo("Success", f"{username} has been removed from the hostel.")

            conn.close()
        else:
            messagebox.showwarning("Incomplete", "Please enter a student username.")
