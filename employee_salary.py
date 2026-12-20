
from tkinter import *
from tkinter import messagebox
import mysql.connector


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "root"
DB_PASSWORD = ""
DB_NAME = "employee_management"


# ==========================================
# EMPLOYEE SALARY CLASS
# ==========================================

class EmployeeSalary:

    def __init__(self, master):

        self.master = master

        self.root = Toplevel(master)
        self.root.title("Employee Management System - Salary")
        self.root.geometry("1000x650+150+50")
        self.root.configure(bg="#F4F6F9")
        self.root.resizable(False, False)

        self.create_variables()
        self.create_database_and_table()
        self.create_widgets()

        self.root.transient(master)
        self.root.lift()
        self.root.focus_force()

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
    # CREATE DATABASE AND SALARY TABLE
    # ======================================

    def create_database_and_table(self):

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

            cur.close()
            con.close()

            con = self.get_connection()
            cur = con.cursor()

            cur.execute("""
                CREATE TABLE IF NOT EXISTS salary (
                    emp_id INT PRIMARY KEY,
                    basic DOUBLE DEFAULT 0,
                    hra DOUBLE DEFAULT 0,
                    allowance DOUBLE DEFAULT 0,
                    overtime DOUBLE DEFAULT 0,
                    pf DOUBLE DEFAULT 0,
                    tax DOUBLE DEFAULT 0,
                    deduction DOUBLE DEFAULT 0,
                    gross DOUBLE DEFAULT 0,
                    net DOUBLE DEFAULT 0
                )
            """)

            con.commit()

        except mysql.connector.Error as e:

            messagebox.showerror(
                "Database Error",
                str(e),
                parent=self.root
            )

        finally:

            if cur:
                cur.close()

            if con and con.is_connected():
                con.close()

    # ======================================
    # CONVERT EMPLOYEE ID
    # ======================================

    def get_emp_id(self, value):

        value = value.strip().upper()

        if value.startswith("EMP"):
            value = value[3:]

        if not value.isdigit():
            raise ValueError(
                "Enter valid Employee ID. Example: EMP001"
            )

        emp_id = int(value)

        if emp_id <= 0:
            raise ValueError("Invalid Employee ID.")

        return emp_id

    # ======================================
    # CHECK EMPLOYEE EXISTS
    # ======================================

    def employee_exists(self, emp_id):

        con = None
        cur = None

        try:

            con = self.get_connection()
            cur = con.cursor()

            cur.execute(
                "SELECT emp_id FROM employees WHERE emp_id=%s",
                (emp_id,)
            )

            result = cur.fetchone()

            return result is not None

        finally:

            if cur:
                cur.close()

            if con and con.is_connected():
                con.close()

    # ======================================
    # VARIABLES
    # ======================================

    def create_variables(self):

        self.emp_id = StringVar()

        self.basic = StringVar()
        self.hra = StringVar()
        self.allowance = StringVar()
        self.overtime = StringVar()

        self.pf = StringVar()
        self.tax = StringVar()
        self.deduction = StringVar()

        self.gross = StringVar()
        self.net = StringVar()

    # ======================================
    # MAIN GUI DESIGN
    # ======================================

    def create_widgets(self):

        header = Frame(
            self.root,
            bg="#173F68",
            height=70
        )

        header.pack(fill=X)

        Label(
            header,
            text="EMPLOYEE SALARY MANAGEMENT",
            font=("Arial", 22, "bold"),
            bg="#173F68",
            fg="white"
        ).pack(pady=18)

        main_frame = Frame(
            self.root,
            bg="white",
            bd=1,
            relief=SOLID
        )

        main_frame.place(
            x=30,
            y=95,
            width=940,
            height=480
        )

        # EMPLOYEE INFORMATION

        Label(
            main_frame,
            text="EMPLOYEE INFORMATION",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#173F68"
        ).place(x=30, y=20)

        Label(
            main_frame,
            text="Employee ID",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#333333"
        ).place(x=30, y=65)

        Entry(
            main_frame,
            textvariable=self.emp_id,
            font=("Arial", 12),
            bd=1,
            relief=SOLID
        ).place(
            x=180,
            y=62,
            width=220,
            height=32
        )

        # EARNINGS

        Label(
            main_frame,
            text="EARNINGS",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#173F68"
        ).place(x=30, y=120)

        earning_fields = [
            ("Basic Salary", self.basic, 165),
            ("HRA", self.hra, 215),
            ("Allowance", self.allowance, 265),
            ("Overtime", self.overtime, 315)
        ]

        for text, variable, y in earning_fields:

            Label(
                main_frame,
                text=text,
                font=("Arial", 11),
                bg="white",
                fg="#333333"
            ).place(x=30, y=y)

            Entry(
                main_frame,
                textvariable=variable,
                font=("Arial", 11),
                bd=1,
                relief=SOLID
            ).place(
                x=180,
                y=y-3,
                width=220,
                height=30
            )

        # DEDUCTIONS

        Label(
            main_frame,
            text="DEDUCTIONS",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#173F68"
        ).place(x=500, y=120)

        deduction_fields = [
            ("PF", self.pf, 165),
            ("Tax", self.tax, 215),
            ("Other Deduction", self.deduction, 265)
        ]

        for text, variable, y in deduction_fields:

            Label(
                main_frame,
                text=text,
                font=("Arial", 11),
                bg="white",
                fg="#333333"
            ).place(x=500, y=y)

            Entry(
                main_frame,
                textvariable=variable,
                font=("Arial", 11),
                bd=1,
                relief=SOLID
            ).place(
                x=680,
                y=y-3,
                width=220,
                height=30
            )

        # GROSS SALARY

        Label(
            main_frame,
            text="Gross Salary",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#173F68"
        ).place(x=500, y=325)

        Entry(
            main_frame,
            textvariable=self.gross,
            font=("Arial", 12, "bold"),
            bd=1,
            relief=SOLID,
            state="readonly",
            readonlybackground="#E8EEF5"
        ).place(
            x=680,
            y=322,
            width=220,
            height=32
        )

        # NET SALARY

        Label(
            main_frame,
            text="Net Salary",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="green"
        ).place(x=500, y=375)

        Entry(
            main_frame,
            textvariable=self.net,
            font=("Arial", 12, "bold"),
            bd=1,
            relief=SOLID,
            state="readonly",
            readonlybackground="#E7F5E9",
            fg="green"
        ).place(
            x=680,
            y=372,
            width=220,
            height=32
        )

        # BUTTONS

        Button(
            main_frame,
            text="Calculate",
            font=("Arial", 11, "bold"),
            bg="#173F68",
            fg="white",
            activebackground="#245A8D",
            activeforeground="white",
            cursor="hand2",
            command=self.calculate_salary
        ).place(x=30, y=420, width=130, height=40)

        Button(
            main_frame,
            text="Save / Update",
            font=("Arial", 11, "bold"),
            bg="#198754",
            fg="white",
            activebackground="#146C43",
            activeforeground="white",
            cursor="hand2",
            command=self.save_salary
        ).place(x=180, y=420, width=150, height=40)

        Button(
            main_frame,
            text="Search",
            font=("Arial", 11, "bold"),
            bg="#F0A500",
            fg="black",
            cursor="hand2",
            command=self.search_salary
        ).place(x=350, y=420, width=130, height=40)

        Button(
            main_frame,
            text="Clear",
            font=("Arial", 11, "bold"),
            bg="#555555",
            fg="white",
            cursor="hand2",
            command=self.clear_fields
        ).place(x=500, y=420, width=130, height=40)

        Button(
            main_frame,
            text="Close",
            font=("Arial", 11, "bold"),
            bg="#DC3545",
            fg="white",
            cursor="hand2",
            command=self.root.destroy
        ).place(x=650, y=420, width=130, height=40)

        # FOOTER

        footer = Frame(
            self.root,
            bg="#173F68",
            height=35
        )

        footer.pack(side=BOTTOM, fill=X)

        Label(
            footer,
            text="Employee Management System",
            font=("Arial", 10, "bold"),
            bg="#173F68",
            fg="white"
        ).pack(side=LEFT, padx=20, pady=8)

        Label(
            footer,
            text="Salary Management Module",
            font=("Arial", 10),
            bg="#173F68",
            fg="white"
        ).pack(side=RIGHT, padx=20, pady=8)

    # ======================================
    # GET AMOUNT
    # ======================================

    def get_amount(self, variable, field_name):

        value = variable.get().strip()

        if value == "":
            return 0.0

        try:
            amount = float(value)

        except ValueError:
            raise ValueError(
                field_name + " must be a valid number."
            )

        if amount < 0:
            raise ValueError(
                field_name + " cannot be negative."
            )

        return amount

    # ======================================
    # CALCULATE SALARY
    # ======================================

    def calculate_salary(self):

        try:

            basic = self.get_amount(self.basic, "Basic Salary")
            hra = self.get_amount(self.hra, "HRA")
            allowance = self.get_amount(self.allowance, "Allowance")
            overtime = self.get_amount(self.overtime, "Overtime")

            pf = self.get_amount(self.pf, "PF")
            tax = self.get_amount(self.tax, "Tax")
            deduction = self.get_amount(
                self.deduction, "Other Deduction"
            )

            gross = basic + hra + allowance + overtime

            net = gross - pf - tax - deduction

            if net < 0:
                messagebox.showerror(
                    "Invalid Salary",
                    "Deductions cannot exceed Gross Salary.",
                    parent=self.root
                )
                return False

            self.gross.set(f"{gross:.2f}")
            self.net.set(f"{net:.2f}")

            return True

        except ValueError as e:

            messagebox.showerror(
                "Input Error",
                str(e),
                parent=self.root
            )

            return False

    # ======================================
    # SAVE / UPDATE SALARY
    # ======================================

    def save_salary(self):

        try:

            emp_id = self.get_emp_id(self.emp_id.get())

            # CHECK EMPLOYEE EXISTS

            if not self.employee_exists(emp_id):

                messagebox.showerror(
                    "Employee Not Found",
                    "This Employee ID does not exist.\n"
                    "Please add the employee first.",
                    parent=self.root
                )

                return

            if not self.calculate_salary():
                return

            values = (
                emp_id,
                self.get_amount(self.basic, "Basic Salary"),
                self.get_amount(self.hra, "HRA"),
                self.get_amount(self.allowance, "Allowance"),
                self.get_amount(self.overtime, "Overtime"),
                self.get_amount(self.pf, "PF"),
                self.get_amount(self.tax, "Tax"),
                self.get_amount(self.deduction, "Other Deduction"),
                float(self.gross.get()),
                float(self.net.get())
            )

            con = self.get_connection()
            cur = con.cursor()

            cur.execute("""
                INSERT INTO salary (
                    emp_id, basic, hra, allowance, overtime,
                    pf, tax, deduction, gross, net
                )
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)

                ON DUPLICATE KEY UPDATE
                    basic=VALUES(basic),
                    hra=VALUES(hra),
                    allowance=VALUES(allowance),
                    overtime=VALUES(overtime),
                    pf=VALUES(pf),
                    tax=VALUES(tax),
                    deduction=VALUES(deduction),
                    gross=VALUES(gross),
                    net=VALUES(net)
            """, values)

            con.commit()

            cur.close()
            con.close()

            messagebox.showinfo(
                "Success",
                "Employee Salary Saved / Updated Successfully!",
                parent=self.root
            )

        except ValueError as e:

            messagebox.showerror(
                "Invalid Input",
                str(e),
                parent=self.root
            )

        except mysql.connector.Error as e:

            messagebox.showerror(
                "Database Error",
                str(e),
                parent=self.root
            )

    # ======================================
    # SEARCH SALARY
    # ======================================

    def search_salary(self):

        try:

            emp_id = self.get_emp_id(self.emp_id.get())

            con = self.get_connection()
            cur = con.cursor()

            cur.execute(
                "SELECT * FROM salary WHERE emp_id=%s",
                (emp_id,)
            )

            row = cur.fetchone()

            cur.close()
            con.close()

            if row:

                self.emp_id.set(self.format_emp_id(row[0]))

                self.basic.set(str(row[1]))
                self.hra.set(str(row[2]))
                self.allowance.set(str(row[3]))
                self.overtime.set(str(row[4]))

                self.pf.set(str(row[5]))
                self.tax.set(str(row[6]))
                self.deduction.set(str(row[7]))

                self.gross.set(str(row[8]))
                self.net.set(str(row[9]))

                messagebox.showinfo(
                    "Success",
                    "Salary Record Found Successfully!",
                    parent=self.root
                )

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Salary Record Not Found!",
                    parent=self.root
                )

        except ValueError as e:

            messagebox.showerror(
                "Invalid Employee ID",
                str(e),
                parent=self.root
            )

        except mysql.connector.Error as e:

            messagebox.showerror(
                "Database Error",
                str(e),
                parent=self.root
            )

    # ======================================
    # FORMAT EMPLOYEE ID
    # ======================================

    def format_emp_id(self, emp_id):
        return f"EMP{int(emp_id):03d}"

    # ======================================
    # CLEAR FIELDS
    # ======================================

    def clear_fields(self):

        self.emp_id.set("")

        self.basic.set("")
        self.hra.set("")
        self.allowance.set("")
        self.overtime.set("")

        self.pf.set("")
        self.tax.set("")
        self.deduction.set("")

        self.gross.set("")
        self.net.set("")


# ==========================================
# DIRECT TESTING
# ==========================================

if __name__ == "__main__":

    test_root = Tk()
    test_root.withdraw()

    EmployeeSalary(test_root)

    test_root.mainloop()
