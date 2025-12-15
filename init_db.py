# init_db.py
import sqlite3

def init_db():
    conn = sqlite3.connect("hostel.db")
    cursor = conn.cursor()

    # Create tables
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT CHECK(role IN ('student','manager')) NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Rooms (
        room_id INTEGER PRIMARY KEY AUTOINCREMENT,
        room_number TEXT UNIQUE NOT NULL,
        capacity INTEGER DEFAULT 1,
        
        status TEXT CHECK(status IN ('available','occupied')) DEFAULT 'available'
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Allocations (
        allocation_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        room_id INTEGER NOT NULL,
        allocation_date TEXT DEFAULT (date('now')),
        FOREIGN KEY(student_id) REFERENCES Users(user_id),
        FOREIGN KEY(room_id) REFERENCES Rooms(room_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Payments (
        payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        room_id INTEGER NOT NULL,
        amount_paid REAL NOT NULL,
        payment_date TEXT DEFAULT (date('now')),
        FOREIGN KEY(student_id) REFERENCES Users(user_id),
        FOREIGN KEY(room_id) REFERENCES Rooms(room_id)
    )
    """)
    rooms = [
        ("101",2,"available"),
        ("102",2,"available"),
        ("103",2,"available"),
        ("104",2,"available"),
        ("105",2,"available"),
        ("106",2,"available"),
        ("107",2,"available"),
    ]
    conn.executemany("""
     INSERT OR IGNORE INTO Rooms(room_number, capacity, status)
     VALUES(?,?,?)""",rooms)

    conn.commit()
    conn.close()
