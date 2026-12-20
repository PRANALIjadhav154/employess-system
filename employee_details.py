
from tkinter import *
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from datetime import date
import mysql.connector


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "root"
DB_PASSWORD = ""
DB_NAME = "employee_management"


class EmployeeManager:

    def __init__(self):
        self.create_database_and_table()

    # ======================================
    # DATABASE CONNECTION
    # ======================================

    def get_connection(self):
        return mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )

    # ======================================
    # CREATE DATABASE AND TABLE
    # ======================================

    def create_database_and_table(self):

        try:
            conn = mysql.connector.connect(
                host=DB_HOST,
                port=DB_PORT,
                user=DB_USER,
                password=DB_PASSWORD
            )

            cursor = conn.cursor()

            cursor.execute(
                f"CREATE DATABASE IF NOT EXISTS {DB_NAME}"
            )

            cursor.close()
            conn.close()

            conn = self.get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    emp_id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    dob DATE NOT NULL,
                    doj DATE NOT NULL,
                    gender VARCHAR(20) NOT NULL,
                    mobile VARCHAR(10) NOT NULL,
                    designation VARCHAR(100) NOT NULL,
                    address TEXT NOT NULL
                )
            """)

            conn.commit()
            cursor.close()
            conn.close()

        except mysql.connector.Error as e:
            messagebox.showerror(
                "Database Error",
                f"Database connection failed:\n{e}"
            )

    # ======================================
    # EMPLOYEE ID FORMAT
    # ======================================

    def format_emp_id(self, emp_id):
        return f"EMP{int(emp_id):03d}"

    def get_emp_id(self, value):

        value = value.strip().upper()

        if value.startswith("EMP"):
            value = value[3:]

        if not value.isdigit():
            raise ValueError("Enter valid Employee ID. Example: EMP001")

        return int(value)

    def get_next_emp_id(self):

        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT AUTO_INCREMENT
            FROM information_schema.TABLES
            WHERE TABLE_SCHEMA = %s
            AND TABLE_NAME = 'employees'
        """, (DB_NAME,))

        result = cursor.fetchone()

        cursor.close()
        conn.close()

        next_id = result[0] if result and result[0] else 1

        return self.format_emp_id(next_id)

    # ======================================
    # ADD NEW EMPLOYEE
    # ======================================

    def adding_new_emp(self, master):

        win = Toplevel(master)
        win.title("Add New Employee")
        win.geometry("650x700")
        win.configure(bg="white")
        win.resizable(False, False)

        Label(
            win,
            text="ADD NEW EMPLOYEE",
            font=("Arial", 20, "bold"),
            bg="white",
            fg="#273c75"
        ).pack(pady=15)

        form = Frame(win, bg="white")
        form.pack(padx=30, fill=X)

        def add_field(label, row):

            Label(
                form,
                text=label,
                font=("Arial", 11, "bold"),
                bg="white"
            ).grid(row=row, column=0, sticky="w", pady=9)

        add_field("Employee ID", 0)

        emp_id_var = StringVar(value=self.get_next_emp_id())

        Entry(
            form,
            textvariable=emp_id_var,
            state="readonly",
            font=("Arial", 11),
            width=30
        ).grid(row=0, column=1, pady=9)

        add_field("Employee Name", 1)

        name_entry = Entry(form, font=("Arial", 11), width=30)
        name_entry.grid(row=1, column=1, pady=9)

        add_field("Date of Birth", 2)

        dob_entry = DateEntry(
            form,
            width=28,
            date_pattern="yyyy-mm-dd",
            maxdate=date.today()
        )
        dob_entry.grid(row=2, column=1, pady=9)

        add_field("Date of Joining", 3)

        doj_entry = DateEntry(
            form,
            width=28,
            date_pattern="yyyy-mm-dd",
            maxdate=date.today()
        )
        doj_entry.grid(row=3, column=1, pady=9)

        add_field("Gender", 4)

        gender_var = StringVar(value="Male")

        gender_frame = Frame(form, bg="white")
        gender_frame.grid(row=4, column=1, sticky="w")

        Radiobutton(
            gender_frame,
            text="Male",
            variable=gender_var,
            value="Male",
            bg="white"
        ).pack(side=LEFT)

        Radiobutton(
            gender_frame,
            text="Female",
            variable=gender_var,
            value="Female",
            bg="white"
        ).pack(side=LEFT)

        Radiobutton(
            gender_frame,
            text="Other",
            variable=gender_var,
            value="Other",
            bg="white"
        ).pack(side=LEFT)

        add_field("Mobile Number", 5)

        mobile_entry = Entry(form, font=("Arial", 11), width=30)
        mobile_entry.grid(row=5, column=1, pady=9)

        add_field("Designation", 6)

        designation_entry = Entry(
            form,
            font=("Arial", 11),
            width=30
        )
        designation_entry.grid(row=6, column=1, pady=9)

        add_field("Address", 7)

        address_entry = Text(
            form,
            font=("Arial", 11),
            width=30,
            height=4
        )
        address_entry.grid(row=7, column=1, pady=9)

        # SAVE EMPLOYEE

        def save_employee():

            name = name_entry.get().strip()
            dob = dob_entry.get_date()
            doj = doj_entry.get_date()
            gender = gender_var.get()
            mobile = mobile_entry.get().strip()
            designation = designation_entry.get().strip()
            address = address_entry.get("1.0", END).strip()

            if not all([
                name, mobile, designation, address
            ]):
                messagebox.showwarning(
                    "Warning",
                    "Please fill all fields.",
                    parent=win
                )
                return

            if len(mobile) != 10 or not mobile.isdigit() or mobile[0] not in "6789":
                messagebox.showwarning(
                    "Invalid Mobile",
                    "Enter a valid 10-digit Indian mobile number.",
                    parent=win
                )
                return

            if dob >= date.today():
                messagebox.showwarning(
                    "Invalid DOB",
                    "Date of Birth must be before today.",
                    parent=win
                )
                return

            if doj > date.today():
                messagebox.showwarning(
                    "Invalid DOJ",
                    "Date of Joining cannot be in the future.",
                    parent=win
                )
                return

            if dob >= doj:
                messagebox.showwarning(
                    "Invalid Dates",
                    "Date of Birth must be before Date of Joining.",
                    parent=win
                )
                return

            try:
                conn = self.get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    INSERT INTO employees
                    (name, dob, doj, gender, mobile, designation, address)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """, (
                    name, dob, doj, gender,
                    mobile, designation, address
                ))

                new_id = cursor.lastrowid

                conn.commit()
                cursor.close()
                conn.close()

                messagebox.showinfo(
                    "Success",
                    f"Employee added successfully!\nEmployee ID: {self.format_emp_id(new_id)}",
                    parent=win
                )

                win.destroy()

            except mysql.connector.Error as e:
                messagebox.showerror(
                    "Database Error",
                    str(e),
                    parent=win
                )

        Button(
            win,
            text="SAVE EMPLOYEE",
            font=("Arial", 12, "bold"),
            bg="#273c75",
            fg="white",
            width=20,
            command=save_employee
        ).pack(pady=20)

        Button(
            win,
            text="CLOSE",
            font=("Arial", 11, "bold"),
            bg="#e84118",
            fg="white",
            width=15,
            command=win.destroy
        ).pack()

    # ======================================
    # SEARCH EMPLOYEE
    # ======================================

    def searching_employee(self, master):

        win = Toplevel(master)
        win.title("Search Employee")
        win.geometry("550x500")
        win.configure(bg="white")

        Label(
            win,
            text="SEARCH EMPLOYEE",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#273c75"
        ).pack(pady=20)

        Label(
            win,
            text="Enter Employee ID (EMP001):",
            font=("Arial", 11),
            bg="white"
        ).pack()

        emp_entry = Entry(win, font=("Arial", 12), width=25)
        emp_entry.pack(pady=10)

        result_frame = Frame(win, bg="white")
        result_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

        def search():

            for widget in result_frame.winfo_children():
                widget.destroy()

            try:
                emp_id = self.get_emp_id(emp_entry.get())

                conn = self.get_connection()
                cursor = conn.cursor()

                cursor.execute(
                    "SELECT * FROM employees WHERE emp_id = %s",
                    (emp_id,)
                )

                employee = cursor.fetchone()

                cursor.close()
                conn.close()

                if not employee:
                    messagebox.showinfo(
                        "Not Found",
                        "Employee not found.",
                        parent=win
                    )
                    return

                labels = [
                    "Employee ID",
                    "Name",
                    "Date of Birth",
                    "Date of Joining",
                    "Gender",
                    "Mobile",
                    "Designation",
                    "Address"
                ]

                for i, value in enumerate(employee):

                    if i == 0:
                        value = self.format_emp_id(value)

                    Label(
                        result_frame,
                        text=f"{labels[i]} : {value}",
                        font=("Arial", 11),
                        bg="white",
                        anchor="w",
                        wraplength=450
                    ).pack(fill=X, pady=5)

            except ValueError as e:
                messagebox.showwarning(
                    "Invalid ID",
                    str(e),
                    parent=win
                )

            except mysql.connector.Error as e:
                messagebox.showerror(
                    "Database Error",
                    str(e),
                    parent=win
                )

        Button(
            win,
            text="SEARCH",
            bg="#273c75",
            fg="white",
            font=("Arial", 11, "bold"),
            width=15,
            command=search
        ).pack(pady=10)

        Button(
            win,
            text="CLOSE",
            bg="#e84118",
            fg="white",
            width=15,
            command=win.destroy
        ).pack(pady=5)

    # ======================================
    # UPDATE EMPLOYEE
    # ======================================

    def updating_employee(self, master):

        win = Toplevel(master)
        win.title("Update Employee")
        win.geometry("600x650")
        win.configure(bg="white")

        Label(
            win,
            text="UPDATE EMPLOYEE",
            font=("Arial", 20, "bold"),
            bg="white",
            fg="#273c75"
        ).pack(pady=15)

        search_frame = Frame(win, bg="white")
        search_frame.pack(pady=10)

        Label(
            search_frame,
            text="Employee ID:",
            bg="white",
            font=("Arial", 11, "bold")
        ).pack(side=LEFT, padx=5)

        emp_entry = Entry(search_frame, font=("Arial", 11))
        emp_entry.pack(side=LEFT, padx=5)

        form = Frame(win, bg="white")
        form.pack(padx=30, fill=X)

        def make_label(text, row):
            Label(
                form,
                text=text,
                font=("Arial", 11, "bold"),
                bg="white"
            ).grid(row=row, column=0, sticky="w", pady=7)

        make_label("Name", 0)
        name_entry = Entry(form, width=30, font=("Arial", 11))
        name_entry.grid(row=0, column=1, pady=7)

        make_label("Date of Birth", 1)
        dob_entry = DateEntry(
            form,
            width=28,
            date_pattern="yyyy-mm-dd",
            maxdate=date.today()
        )
        dob_entry.grid(row=1, column=1, pady=7)

        make_label("Date of Joining", 2)
        doj_entry = DateEntry(
            form,
            width=28,
            date_pattern="yyyy-mm-dd",
            maxdate=date.today()
        )
        doj_entry.grid(row=2, column=1, pady=7)

        make_label("Gender", 3)
        gender_var = StringVar(value="Male")

        gender_frame = Frame(form, bg="white")
        gender_frame.grid(row=3, column=1, sticky="w")

        for gender in ["Male", "Female", "Other"]:
            Radiobutton(
                gender_frame,
                text=gender,
                variable=gender_var,
                value=gender,
                bg="white"
            ).pack(side=LEFT)

        make_label("Mobile", 4)
        mobile_entry = Entry(form, width=30, font=("Arial", 11))
        mobile_entry.grid(row=4, column=1, pady=7)

        make_label("Designation", 5)
        designation_entry = Entry(form, width=30, font=("Arial", 11))
        designation_entry.grid(row=5, column=1, pady=7)

        make_label("Address", 6)
        address_entry = Text(form, width=30, height=4, font=("Arial", 11))
        address_entry.grid(row=6, column=1, pady=7)

        selected_id = [None]

        def load_employee():

            try:
                emp_id = self.get_emp_id(emp_entry.get())

                conn = self.get_connection()
                cursor = conn.cursor()

                cursor.execute(
                    "SELECT * FROM employees WHERE emp_id = %s",
                    (emp_id,)
                )

                employee = cursor.fetchone()

                cursor.close()
                conn.close()

                if not employee:
                    messagebox.showinfo(
                        "Not Found",
                        "Employee not found.",
                        parent=win
                    )
                    return

                selected_id[0] = emp_id

                name_entry.delete(0, END)
                name_entry.insert(0, employee[1])

                dob_entry.set_date(employee[2])
                doj_entry.set_date(employee[3])
                gender_var.set(employee[4])

                mobile_entry.delete(0, END)
                mobile_entry.insert(0, employee[5])

                designation_entry.delete(0, END)
                designation_entry.insert(0, employee[6])

                address_entry.delete("1.0", END)
                address_entry.insert("1.0", employee[7])

                messagebox.showinfo(
                    "Success",
                    "Employee record loaded.",
                    parent=win
                )

            except ValueError as e:
                messagebox.showwarning(
                    "Invalid ID",
                    str(e),
                    parent=win
                )

            except mysql.connector.Error as e:
                messagebox.showerror(
                    "Database Error",
                    str(e),
                    parent=win
                )

        def update_employee():

            if selected_id[0] is None:
                messagebox.showwarning(
                    "Warning",
                    "First search an employee.",
                    parent=win
                )
                return

            name = name_entry.get().strip()
            dob = dob_entry.get_date()
            doj = doj_entry.get_date()
            gender = gender_var.get()
            mobile = mobile_entry.get().strip()
            designation = designation_entry.get().strip()
            address = address_entry.get("1.0", END).strip()

            if not all([name, mobile, designation, address]):
                messagebox.showwarning(
                    "Warning",
                    "Please fill all fields.",
                    parent=win
                )
                return

            if len(mobile) != 10 or not mobile.isdigit() or mobile[0] not in "6789":
                messagebox.showwarning(
                    "Invalid Mobile",
                    "Enter a valid 10-digit mobile number.",
                    parent=win
                )
                return

            if dob >= date.today() or doj > date.today() or dob >= doj:
                messagebox.showwarning(
                    "Invalid Dates",
                    "Please enter valid DOB and DOJ.",
                    parent=win
                )
                return

            try:
                conn = self.get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    UPDATE employees
                    SET name=%s, dob=%s, doj=%s, gender=%s,
                        mobile=%s, designation=%s, address=%s
                    WHERE emp_id=%s
                """, (
                    name, dob, doj, gender, mobile,
                    designation, address, selected_id[0]
                ))

                conn.commit()

                cursor.close()
                conn.close()

                messagebox.showinfo(
                    "Success",
                    "Employee updated successfully!",
                    parent=win
                )

                win.destroy()

            except mysql.connector.Error as e:
                messagebox.showerror(
                    "Database Error",
                    str(e),
                    parent=win
                )

        Button(
            search_frame,
            text="LOAD",
            bg="#273c75",
            fg="white",
            command=load_employee
        ).pack(side=LEFT, padx=5)

        Button(
            win,
            text="UPDATE EMPLOYEE",
            bg="#44bd32",
            fg="white",
            font=("Arial", 11, "bold"),
            width=22,
            command=update_employee
        ).pack(pady=15)

        Button(
            win,
            text="CLOSE",
            bg="#e84118",
            fg="white",
            width=15,
            command=win.destroy
        ).pack()

    # ======================================
    # DELETE EMPLOYEE
    # ======================================

    def deleting_employee(self, master):

        win = Toplevel(master)
        win.title("Delete Employee")
        win.geometry("450x250")
        win.configure(bg="white")

        Label(
            win,
            text="DELETE EMPLOYEE",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#c23616"
        ).pack(pady=20)

        Label(
            win,
            text="Enter Employee ID (EMP001):",
            bg="white",
            font=("Arial", 11)
        ).pack()

        emp_entry = Entry(win, font=("Arial", 12), width=25)
        emp_entry.pack(pady=10)

        def delete_employee():

            try:
                emp_id = self.get_emp_id(emp_entry.get())

                conn = self.get_connection()
                cursor = conn.cursor()

                cursor.execute(
                    "SELECT name FROM employees WHERE emp_id = %s",
                    (emp_id,)
                )

                employee = cursor.fetchone()

                if not employee:
                    cursor.close()
                    conn.close()

                    messagebox.showinfo(
                        "Not Found",
                        "Employee not found.",
                        parent=win
                    )
                    return

                confirm = messagebox.askyesno(
                    "Confirm Delete",
                    f"Delete employee {employee[0]}?",
                    parent=win
                )

                if not confirm:
                    cursor.close()
                    conn.close()
                    return

                cursor.execute(
                    "DELETE FROM employees WHERE emp_id = %s",
                    (emp_id,)
                )

                conn.commit()

                cursor.close()
                conn.close()

                messagebox.showinfo(
                    "Success",
                    "Employee deleted successfully!",
                    parent=win
                )

                win.destroy()

            except ValueError as e:
                messagebox.showwarning(
                    "Invalid ID",
                    str(e),
                    parent=win
                )

            except mysql.connector.Error as e:
                messagebox.showerror(
                    "Database Error",
                    str(e),
                    parent=win
                )

        Button(
            win,
            text="DELETE EMPLOYEE",
            bg="#c23616",
            fg="white",
            font=("Arial", 11, "bold"),
            command=delete_employee
        ).pack(pady=10)

        Button(
            win,
            text="CLOSE",
            bg="#273c75",
            fg="white",
            command=win.destroy
        ).pack()

    # ======================================
    # VIEW ALL EMPLOYEES
    # ======================================

    def view_all_employees(self, master):

        win = Toplevel(master)
        win.title("All Employees")
        win.geometry("1100x550")
        win.configure(bg="white")

        Label(
            win,
            text="ALL EMPLOYEES",
            font=("Arial", 20, "bold"),
            bg="white",
            fg="#273c75"
        ).pack(pady=15)

        table_frame = Frame(win)
        table_frame.pack(fill=BOTH, expand=True, padx=15, pady=10)

        columns = (
            "emp_id", "name", "dob", "doj",
            "gender", "mobile", "designation", "address"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "emp_id": "Employee ID",
            "name": "Name",
            "dob": "Date of Birth",
            "doj": "Date of Joining",
            "gender": "Gender",
            "mobile": "Mobile",
            "designation": "Designation",
            "address": "Address"
        }

        widths = {
            "emp_id": 90,
            "name": 140,
            "dob": 100,
            "doj": 100,
            "gender": 80,
            "mobile": 110,
            "designation": 130,
            "address": 220
        }

        for col in columns:
            tree.heading(col, text=headings[col])
            tree.column(col, width=widths[col], anchor=CENTER)

        scrollbar_y = ttk.Scrollbar(
            table_frame,
            orient=VERTICAL,
            command=tree.yview
        )

        scrollbar_x = ttk.Scrollbar(
            table_frame,
            orient=HORIZONTAL,
            command=tree.xview
        )

        tree.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        tree.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

        try:
            conn = self.get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT * FROM employees
                ORDER BY emp_id DESC
            """)

            employees = cursor.fetchall()

            for employee in employees:

                row = list(employee)
                row[0] = self.format_emp_id(row[0])

                tree.insert("", END, values=row)

            cursor.close()
            conn.close()

            if not employees:
                messagebox.showinfo(
                    "Information",
                    "No employee records found.",
                    parent=win
                )

        except mysql.connector.Error as e:
            messagebox.showerror(
                "Database Error",
                str(e),
                parent=win
            )

        Button(
            win,
            text="CLOSE",
            bg="#e84118",
            fg="white",
            font=("Arial", 11, "bold"),
            width=15,
            command=win.destroy
        ).pack(pady=10)
