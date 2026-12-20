
from tkinter import *
from tkinter import messagebox
import mysql.connector
import hashlib
import os

from employee_dashboard import EmployeeDashboard


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "root"
DB_PASSWORD = ""
DB_NAME = "employee_management"

# Remember file will be stored beside this Python file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REMEMBER_FILE = os.path.join(BASE_DIR, "remember.txt")


# ==========================================
# PASSWORD HASHING
# ==========================================

def hash_password(password):
    return hashlib.sha256(
        password.encode("utf-8")
    ).hexdigest()


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():

    return mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )


# ==========================================
# CREATE DATABASE AND TABLE
# ==========================================

def create_database():

    con = None
    cur = None

    try:

        con = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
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
                username VARCHAR(100) NOT NULL UNIQUE,
                password VARCHAR(255) NOT NULL
            )
        """)

        # Create default admin if not exists

        cur.execute(
            "SELECT id FROM users WHERE username=%s",
            ("admin",)
        )

        user = cur.fetchone()

        if user is None:

            cur.execute("""
                INSERT INTO users (username, password)
                VALUES (%s, %s)
            """, (
                "admin",
                hash_password("admin123")
            ))

        con.commit()

        return True

    except mysql.connector.Error as e:

        messagebox.showerror(
            "Database Error",
            f"Database Connection Failed!\n\n{e}"
        )

        return False

    finally:

        if cur is not None:
            cur.close()

        if con is not None and con.is_connected():
            con.close()


# ==========================================
# EMPLOYEE LOGIN CLASS
# ==========================================

class EmployeeLogin:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Employee Management System - Login"
        )

        self.root.geometry("900x550+250+100")
        self.root.configure(bg="#EAF0F6")
        self.root.resizable(False, False)

        self.username = StringVar()
        self.password = StringVar()

        self.remember = BooleanVar(value=False)
        self.show_var = BooleanVar(value=False)

        self.create_widgets()
        self.load_remembered_user()

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close_login
        )

    # ======================================
    # GUI DESIGN
    # ======================================

    def create_widgets(self):

        main_frame = Frame(
            self.root,
            bg="white"
        )

        main_frame.place(
            x=70,
            y=50,
            width=760,
            height=450
        )

        # LEFT PANEL

        left_frame = Frame(
            main_frame,
            bg="#173F68"
        )

        left_frame.place(
            x=0,
            y=0,
            width=340,
            height=450
        )

        Label(
            left_frame,
            text="EMPLOYEE",
            font=("Arial", 25, "bold"),
            bg="#173F68",
            fg="white"
        ).place(x=65, y=120)

        Label(
            left_frame,
            text="MANAGEMENT",
            font=("Arial", 25, "bold"),
            bg="#173F68",
            fg="white"
        ).place(x=45, y=160)

        Label(
            left_frame,
            text="SYSTEM",
            font=("Arial", 25, "bold"),
            bg="#173F68",
            fg="white"
        ).place(x=105, y=200)

        Label(
            left_frame,
            text="Manage Employees Easily",
            font=("Arial", 11),
            bg="#173F68",
            fg="#DCE6F1"
        ).place(x=65, y=270)

        Label(
            left_frame,
            text="Secure Login Portal",
            font=("Arial", 10),
            bg="#173F68",
            fg="white"
        ).place(x=100, y=390)

        # RIGHT PANEL

        right_frame = Frame(
            main_frame,
            bg="white"
        )

        right_frame.place(
            x=340,
            y=0,
            width=420,
            height=450
        )

        Label(
            right_frame,
            text="Welcome Back!",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#173F68"
        ).place(x=65, y=55)

        Label(
            right_frame,
            text="Login to your account",
            font=("Arial", 11),
            bg="white",
            fg="gray"
        ).place(x=68, y=100)

        # USERNAME

        Label(
            right_frame,
            text="Username",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#333333"
        ).place(x=65, y=150)

        self.username_entry = Entry(
            right_frame,
            textvariable=self.username,
            font=("Arial", 12),
            bd=1,
            relief=SOLID
        )

        self.username_entry.place(
            x=65,
            y=180,
            width=290,
            height=38
        )

        # PASSWORD

        Label(
            right_frame,
            text="Password",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#333333"
        ).place(x=65, y=235)

        self.password_entry = Entry(
            right_frame,
            textvariable=self.password,
            font=("Arial", 12),
            bd=1,
            relief=SOLID,
            show="*"
        )

        self.password_entry.place(
            x=65,
            y=265,
            width=290,
            height=38
        )

        # SHOW PASSWORD

        Checkbutton(
            right_frame,
            text="Show Password",
            variable=self.show_var,
            font=("Arial", 9),
            bg="white",
            activebackground="white",
            command=self.toggle_password
        ).place(
            x=65,
            y=310
        )

        # REMEMBER ME

        Checkbutton(
            right_frame,
            text="Remember Me",
            variable=self.remember,
            font=("Arial", 9),
            bg="white",
            activebackground="white"
        ).place(
            x=220,
            y=310
        )

        # LOGIN BUTTON

        Button(
            right_frame,
            text="LOGIN",
            font=("Arial", 13, "bold"),
            bg="#173F68",
            fg="white",
            activebackground="#245A8D",
            activeforeground="white",
            cursor="hand2",
            bd=0,
            command=self.login_user
        ).place(
            x=65,
            y=350,
            width=290,
            height=42
        )

        # FORGOT PASSWORD

        Button(
            right_frame,
            text="Forgot Password?",
            font=("Arial", 9, "underline"),
            bg="white",
            fg="#173F68",
            activebackground="white",
            bd=0,
            cursor="hand2",
            command=self.forgot_password
        ).place(
            x=140,
            y=405
        )

        self.username_entry.focus_set()

        self.root.bind(
            "<Return>",
            lambda event: self.login_user()
        )

    # ======================================
    # SHOW / HIDE PASSWORD
    # ======================================

    def toggle_password(self):

        if self.show_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

    # ======================================
    # REMEMBER USER
    # ======================================

    def load_remembered_user(self):

        if os.path.exists(REMEMBER_FILE):

            try:

                with open(
                    REMEMBER_FILE,
                    "r",
                    encoding="utf-8"
                ) as file:

                    saved_username = file.read().strip()

                if saved_username:
                    self.username.set(saved_username)
                    self.remember.set(True)

            except OSError as e:

                messagebox.showwarning(
                    "Remember Me",
                    str(e),
                    parent=self.root
                )

    def save_remembered_user(self):

        try:

            if self.remember.get():

                with open(
                    REMEMBER_FILE,
                    "w",
                    encoding="utf-8"
                ) as file:

                    file.write(
                        self.username.get().strip()
                    )

            elif os.path.exists(REMEMBER_FILE):

                os.remove(REMEMBER_FILE)

        except OSError as e:

            messagebox.showwarning(
                "Remember Me",
                f"Could not save preference:\n{e}",
                parent=self.root
            )

    # ======================================
    # LOGIN FUNCTION
    # ======================================

    def login_user(self):

        username = self.username.get().strip()
        password = self.password.get()

        if not username:

            messagebox.showerror(
                "Login Error",
                "Please Enter Username",
                parent=self.root
            )

            self.username_entry.focus_set()
            return

        if not password:

            messagebox.showerror(
                "Login Error",
                "Please Enter Password",
                parent=self.root
            )

            self.password_entry.focus_set()
            return

        con = None
        cur = None

        try:

            con = get_connection()
            cur = con.cursor()

            cur.execute("""
                SELECT id, username, password
                FROM users
                WHERE username=%s
            """, (username,))

            user = cur.fetchone()

            if user is None:

                messagebox.showerror(
                    "Login Failed",
                    "Invalid Username or Password!",
                    parent=self.root
                )

                self.password.set("")
                self.password_entry.focus_set()
                return

            stored_password = user[2]
            entered_password = hash_password(password)

            if entered_password != stored_password:

                messagebox.showerror(
                    "Login Failed",
                    "Invalid Username or Password!",
                    parent=self.root
                )

                self.password.set("")
                self.password_entry.focus_set()
                return

            # SAVE REMEMBER ME

            self.save_remembered_user()

            messagebox.showinfo(
                "Login Successful",
                "Welcome to Employee Management System!",
                parent=self.root
            )

            # HIDE LOGIN WINDOW

            self.root.withdraw()

            # OPEN DASHBOARD

            try:

                EmployeeDashboard(self.root)

            except Exception as e:

                self.root.deiconify()

                messagebox.showerror(
                    "Dashboard Error",
                    f"Unable to Open Dashboard!\n\n{e}",
                    parent=self.root
                )

        except mysql.connector.Error as e:

            messagebox.showerror(
                "Database Error",
                f"Unable to connect to database:\n{e}",
                parent=self.root
            )

        finally:

            if cur is not None:
                cur.close()

            if con is not None and con.is_connected():
                con.close()

    # ======================================
    # FORGOT PASSWORD
    # ======================================

    def forgot_password(self):

        messagebox.showinfo(
            "Forgot Password",
            "Please contact your system administrator "
            "to reset your password.",
            parent=self.root
        )

    # ======================================
    # CLOSE LOGIN
    # ======================================

    def close_login(self):

        if messagebox.askyesno(
            "Exit",
            "Are you sure you want to exit?",
            parent=self.root
        ):

            self.root.destroy()


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    root = Tk()

    if create_database():

        app = EmployeeLogin(root)

        root.mainloop()

    else:

        root.destroy()
