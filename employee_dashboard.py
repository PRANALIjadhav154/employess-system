
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os

from employee_details import EmployeeManager
from employee_salary import EmployeeSalary


# ==========================================
# PROJECT IMAGE PATH
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

IMAGE_PATH = os.path.join(
    BASE_DIR,
    "img",
    "employee.jpeg"
)


# ==========================================
# EMPLOYEE DASHBOARD
# ==========================================

def EmployeeDashboard(login_root):

    dashboard = Toplevel(login_root)

    dashboard.geometry("1400x700+0+0")
    dashboard.title("Employee Management System - Dashboard")
    dashboard.configure(bg="white")
    dashboard.resizable(False, False)

    dashboard.lift()
    dashboard.focus_force()

    # ======================================
    # HEADER
    # ======================================

    header = Label(
        dashboard,
        text="Welcome to Employee Dashboard",
        font=("Arial", 25, "bold"),
        bg="#173F68",
        fg="white",
        pady=10,
        anchor="w"
    )

    header.pack(fill=X)

    # ======================================
    # EMPLOYEE MANAGER OBJECT
    # ======================================

    try:

        emp_manager = EmployeeManager()

    except Exception as e:

        messagebox.showerror(
            "Employee Manager Error",
            str(e),
            parent=dashboard
        )

        dashboard.destroy()
        login_root.deiconify()
        return None

    # ======================================
    # ADD EMPLOYEE
    # ======================================

    Button(
        dashboard,
        text="Adding New Employee",
        font=("Arial", 15, "bold"),
        bg="tomato",
        fg="white",
        cursor="hand2",
        command=lambda: emp_manager.adding_new_emp(dashboard)
    ).place(
        x=50,
        y=100,
        width=250,
        height=100
    )

    # ======================================
    # UPDATE EMPLOYEE
    # ======================================

    Button(
        dashboard,
        text="Updating Employee",
        font=("Arial", 15, "bold"),
        bg="black",
        fg="white",
        cursor="hand2",
        command=lambda: emp_manager.updating_employee(dashboard)
    ).place(
        x=400,
        y=100,
        width=250,
        height=100
    )

    # ======================================
    # SEARCH EMPLOYEE
    # ======================================

    Button(
        dashboard,
        text="Search An Employee",
        font=("Arial", 15, "bold"),
        bg="navy",
        fg="white",
        cursor="hand2",
        command=lambda: emp_manager.searching_employee(dashboard)
    ).place(
        x=50,
        y=250,
        width=250,
        height=100
    )

    # ======================================
    # DELETE EMPLOYEE
    # ======================================

    Button(
        dashboard,
        text="Delete Employee",
        font=("Arial", 15, "bold"),
        bg="orange",
        fg="navy",
        cursor="hand2",
        command=lambda: emp_manager.deleting_employee(dashboard)
    ).place(
        x=400,
        y=250,
        width=250,
        height=100
    )

    # ======================================
    # GENERATE REPORT
    # ======================================

    Button(
        dashboard,
        text="Generate Report",
        font=("Arial", 15, "bold"),
        bg="yellow",
        fg="red",
        cursor="hand2",
        command=lambda: messagebox.showinfo(
            "Generate Report",
            "Report functionality will be added soon.",
            parent=dashboard
        )
    ).place(
        x=50,
        y=400,
        width=250,
        height=100
    )

    # ======================================
    # CALCULATE SALARY
    # ======================================

    Button(
        dashboard,
        text="Calculate Salary",
        font=("Arial", 15, "bold"),
        bg="#173F68",
        fg="white",
        activebackground="#245A8D",
        activeforeground="white",
        cursor="hand2",
        command=lambda: EmployeeSalary(dashboard)
    ).place(
        x=400,
        y=400,
        width=250,
        height=100
    )

    # ======================================
    # VIEW ALL EMPLOYEES
    # ======================================

    Button(
        dashboard,
        text="View All Employees",
        font=("Arial", 15, "bold"),
        bg="lightgreen",
        fg="purple",
        cursor="hand2",
        command=lambda: emp_manager.view_all_employees(dashboard)
    ).place(
        x=200,
        y=550,
        width=250,
        height=100
    )

    # ======================================
    # DASHBOARD IMAGE
    # ======================================

    try:

        img = Image.open(IMAGE_PATH)

        img = img.resize(
            (650, 570),
            Image.Resampling.LANCZOS
        )

        dash_img = ImageTk.PhotoImage(img)

        image_label = Label(
            dashboard,
            image=dash_img,
            bg="white"
        )

        image_label.image = dash_img

        image_label.place(
            x=700,
            y=80
        )

    except Exception as e:

        Label(
            dashboard,
            text="Employee Management System",
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#173F68"
        ).place(
            x=800,
            y=300
        )

        print("Dashboard Image Error:", e)

    # ======================================
    # LOGOUT FUNCTION
    # ======================================

    def logout():

        answer = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?",
            parent=dashboard
        )

        if answer:

            dashboard.destroy()

            login_root.deiconify()
            login_root.lift()
            login_root.focus_force()

    # ======================================
    # LOGOUT BUTTON
    # ======================================

    Button(
        dashboard,
        text="Logout",
        bg="red",
        fg="white",
        activebackground="darkred",
        activeforeground="white",
        font=("Arial", 15, "bold"),
        cursor="hand2",
        command=logout
    ).place(
        x=1250,
        y=15,
        width=120,
        height=40
    )

    # ======================================
    # CLOSE WINDOW
    # ======================================

    dashboard.protocol(
        "WM_DELETE_WINDOW",
        logout
    )

    return dashboard
