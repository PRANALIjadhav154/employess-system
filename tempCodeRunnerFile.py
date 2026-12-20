
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
import hashlib
import os

# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = ""
DB_NAME = "employee_management"

REMEMBER_FILE = "remember.txt"


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )


def create_database():
    con = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD
    )
    cur = con.cursor()

    cur.execute(
        f"CREATE DATABASE IF NOT EXISTS {DB_NAME}"
    )
    cur.execute(f"USE {DB_NAME}")

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(100) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL
        )
    """)

    cur.execute(
        "SELECT id FROM users WHERE username=%s",
        ("admin",)
    )

    if cur.fetchone() is None:
        password_hash = hashlib.sha256(
            "admin123".encode()
        ).hexdigest()

        cur.execute(
            "INSERT INTO users (username, password) VALUES (%s,%s)",
            ("admin", password_hash)
        )

    con.commit()
    cur.close()
    con.close()


# ==========================================
# PASSWORD HASHING
# ==========================================

def hash_password(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# ==========================================
# LOGIN FUNCTION
# ==========================================

def login_user():
    username = username_entry.get().strip()
    password = password_entry.get()

    if username in ("", "Enter Username") or password in ("", "Enter Password"):
        messagebox.showerror("Error", "Please enter username and password")
        return

    try:
        con = get_connection()
        cur = con.cursor()

        cur.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (username, hash_password(password))
        )

        result = cur.fetchone()

        cur.close()
        con.close()

        if result:
            if remember_var.get():
                with open(REMEMBER_FILE, "w") as f:
                    f.write(username)
            elif os.path.exists(REMEMBER_FILE):
                os.remove(REMEMBER_FILE)

            messagebox.showinfo("Success", "Login Successful!")

            root.withdraw()

            from employee_dashboard import EmployeeDashboard
            EmployeeDashboard(root)

        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid Username or Password"
            )

    except mysql.connector.Error as e:
        messagebox.showerror("Database Error", str(e))


# ==========================================
# FORGOT PASSWORD
# ==========================================

def forgot_password():
    username = username_entry.get().strip()

    if username in ("", "Enter Username"):
        messagebox.showwarning(
            "Forgot Password",
            "Please enter your username first"
        )
        return

    messagebox.showinfo(
        "Forgot Password",
        "Please contact your system administrator to reset your password."
    )


# ==========================================
# SHOW / HIDE PASSWORD
# ==========================================

def show_password():
    password_entry.config(show="")


def hide_password():
    password_entry.config(show="*")


# ==========================================
# PLACEHOLDER FUNCTIONS
# ==========================================

def username_focus_in(event):
    if username_entry.get() == "Enter Username":
        username_entry.delete(0, END)
        username_entry.config(fg="black")


def username_focus_out(event):
    if username_entry.get() == "":
        username_entry.insert(0, "Enter Username")
        username_entry.config(fg="grey")


def password_focus_in(event):
    if password_entry.get() == "Enter Password":
        password_entry.delete(0, END)
        password_entry.config(show="*", fg="black")


def password_focus_out(event):
    if password_entry.get() == "":
        password_entry.config(show="", fg="grey")
        password_entry.insert(0, "Enter Password")


# ==========================================
# MAIN LOGIN WINDOW
# ==========================================

create_database()

root = Tk()
root.title("Employee Management System - Login")
root.geometry("900x550+200+100")
root.configure(bg="#f2f2f2")
root.resizable(False, False)

# Main Frame
main_frame = Frame(
    root,
    bg="white",
    bd=2,
    relief=RIDGE
)
main_frame.place(x=100, y=50, width=700, height=450)

# Left Panel
left_frame = Frame(
    main_frame,
    bg="#183153"
)
left_frame.place(x=0, y=0, width=300, height=450)

Label(
    left_frame,
    text="EMPLOYEE\nMANAGEMENT\nSYSTEM",
    font=("Arial", 22, "bold"),
    bg="#183153",
    fg="white",
    justify=CENTER
).place(x=20, y=130, width=260)

Label(
    left_frame,
    text="Welcome Back!",
    font=("Arial", 14),
    bg="#183153",
    fg="white"
).place(x=65, y=260, width=170)

# Right Panel
right_frame = Frame(
    main_frame,
    bg="white"
)
right_frame.place(x=300, y=0, width=400, height=450)

Label(
    right_frame,
    text="LOGIN ACCOUNT",
    font=("Arial", 22, "bold"),
    bg="white",
    fg="#183153"
).place(x=60, y=55)

# Username
Label(
    right_frame,
    text="Username",
    font=("Arial", 11, "bold"),
    bg="white"
).place(x=60, y=125)

username_entry = Entry(
    right_frame,
    font=("Arial", 12),
    bd=1,
    relief=SOLID
)
username_entry.place(x=60, y=155, width=280, height=35)

username_entry.insert(0, "Enter Username")
username_entry.config(fg="grey")

username_entry.bind("<FocusIn>", username_focus_in)
username_entry.bind("<FocusOut>", username_focus_out)

# Password
Label(
    right_frame,
    text="Password",
    font=("Arial", 11, "bold"),
    bg="white"
).place(x=60, y=210)

password_entry = Entry(
    right_frame,
    font=("Arial", 12),
    bd=1,
    relief=SOLID
)
password_entry.place(x=60, y=240, width=280, height=35)

password_entry.insert(0, "Enter Password")
password_entry.config(fg="grey")

password_entry.bind("<FocusIn>", password_focus_in)
password_entry.bind("<FocusOut>", password_focus_out)

# Show Password
show_var = IntVar(value=0)

Checkbutton(
    right_frame,
    text="Show Password",
    variable=show_var,
    bg="white",
    command=lambda: show_password()
    if show_var.get() else hide_password()
).place(x=60, y=280)

# Remember Me
remember_var = IntVar()

Checkbutton(
    right_frame,
    text="Remember Me",
    variable=remember_var,
    bg="white"
).place(x=60, y=310)

# Load Remembered Username
if os.path.exists(REMEMBER_FILE):
    with open(REMEMBER_FILE, "r") as f:
        saved_username = f.read().strip()

    if saved_username:
        username_entry.delete(0, END)
        username_entry.insert(0, saved_username)
        username_entry.config(fg="black")
        remember_var.set(1)

# Forgot Password
Label(
    right_frame,
    text="Forgot Password?",
    font=("Arial", 10, "underline"),
    bg="white",
    fg="blue",
    cursor="hand2"
).place(x=220, y=310)

# Login Button
Button(
    right_frame,
    text="LOGIN",
    font=("Arial", 12, "bold"),
    bg="#183153",
    fg="white",
    activebackground="#294c75",
    activeforeground="white",
    cursor="hand2",
    command=login_user
).place(x=60, y=355, width=280, height=40)

# Forgot Password Event
for widget in right_frame.winfo_children():
    if isinstance(widget, Label) and widget.cget("text") == "Forgot Password?":
        widget.bind("<Button-1>", lambda event: forgot_password())

root.mainloop()
