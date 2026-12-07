#Project 1: Employee Record System

import tkinter as tk
from tkinter import messagebox

employees = []


def validate_input():
    name = name_entry.get().strip()
    department = department_var.get()
    status = "Full-Time" if full_time_var.get() else "Part-Time"

    if name == "":
        messagebox.showerror("Input Error", "Please enter an employee name.")
        return None
    if department == "Select Department":
        messagebox.showerror("Input Error", "Please select a department.")
        return None
    return {"name": name, "department": department, "status": status}


def display_employees():
    employee_listbox.delete(0, tk.END)
    for employee in employees:
        line = employee["name"] + " | " + employee["department"] + " | " + employee["status"]
        employee_listbox.insert(tk.END, line)


def clear_inputs():
    name_entry.delete(0, tk.END)
    department_var.set("Select Department")
    full_time_var.set(False)
    employee_listbox.selection_clear(0, tk.END)


def add_employee():
    employee = validate_input()
    if employee is None:
        return
    employees.append(employee)
    display_employees()
    clear_inputs()


def select_employee(event):
    selected = employee_listbox.curselection()
    if not selected:
        return
    employee = employees[selected[0]]
    name_entry.delete(0, tk.END)
    name_entry.insert(0, employee["name"])
    department_var.set(employee["department"])
    full_time_var.set(employee["status"] == "Full-Time")


def edit_employee():
    selected = employee_listbox.curselection()
    if not selected:
        messagebox.showerror("Selection Error", "Please select an employee to edit.")
        return
    employee = validate_input()
    if employee is None:
        return
    employees[selected[0]] = employee
    display_employees()
    clear_inputs()


def quit_application():
    window.destroy()


window = tk.Tk()
window.title("Employee Record System")
window.geometry("650x470")

# Application heading
tk.Label(window, text="Employee Record System", font=("Arial", 17, "bold"),
         relief="ridge", borderwidth=2, padx=12, pady=8).pack(pady=12)

# Input fields
form_frame = tk.Frame(window)
form_frame.pack(padx=15, pady=5)

tk.Label(form_frame, text="Employee Name:", relief="solid", borderwidth=1,
         padx=6, pady=4).grid(row=0, column=0, padx=8, pady=6, sticky="e")
name_entry = tk.Entry(form_frame, width=32)
name_entry.grid(row=0, column=1, padx=8, pady=6)

tk.Label(form_frame, text="Department:", relief="solid", borderwidth=1,
         padx=6, pady=4).grid(row=1, column=0, padx=8, pady=6, sticky="e")
department_var = tk.StringVar(window)
department_var.set("Select Department")
department_options = ["Human Resources", "Finance", "Information Technology",
                      "Marketing", "Operations"]
department_menu = tk.OptionMenu(form_frame, department_var, *department_options)
department_menu.config(width=25)
department_menu.grid(row=1, column=1, padx=8, pady=6)

tk.Label(form_frame, text="Employment Status:", relief="solid", borderwidth=1,
         padx=6, pady=4).grid(row=2, column=0, padx=8, pady=6, sticky="e")
full_time_var = tk.BooleanVar(value=False)
tk.Checkbutton(form_frame, text="Full-Time (unchecked = Part-Time)",
               variable=full_time_var).grid(row=2, column=1, padx=8, pady=6, sticky="w")

# Action buttons
button_frame = tk.Frame(window)
button_frame.pack(pady=8)
tk.Button(button_frame, text="Add Employee", command=add_employee,
          padx=10, pady=4).pack(side="left", padx=8)
tk.Button(button_frame, text="Edit Employee", command=edit_employee,
          padx=10, pady=4).pack(side="left", padx=8)

# Employee record display with linked vertical scrollbar
tk.Label(window, text="Employee Record Display", font=("Arial", 12, "bold"),
         relief="groove", borderwidth=2, padx=10, pady=5).pack(pady=(10, 5))
list_frame = tk.Frame(window)
list_frame.pack(padx=15, pady=5)
employee_listbox = tk.Listbox(list_frame, width=76, height=6, exportselection=False)
scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=employee_listbox.yview)
employee_listbox.config(yscrollcommand=scrollbar.set)
employee_listbox.pack(side="left")
scrollbar.pack(side="right", fill="y")
employee_listbox.bind("<<ListboxSelect>>", select_employee)

tk.Button(window, text="Quit", command=quit_application, padx=20, pady=4).pack(pady=12)
window.mainloop()
