#Project 2 Part 2

from tkinter import *
from PIL import ImageTk, Image
import pandas as pd

# Window setup

window = Tk()
window.title("CCSU Mobile App")
window.geometry("850x850")
window.resizable(0, 0)
window.configure(bg="light blue")

# Add the CCSU logo
img = Image.open("logo1.png")
img = img.resize((100, 100), Image.Resampling.LANCZOS)
img = img.convert("RGBA")
data = img.getdata()
newData = []

for item in data:
    if item[:3] == (255, 255, 255):
        newData.append((255, 255, 255, 0))
    else:
        newData.append(item)

img.putdata(newData)

# Convert image for Tkinter
logo = ImageTk.PhotoImage(img)
logoLabel = Label(window, image=logo, bg="light blue")
logoLabel.place(x=1, y=1)

# Read the CSV file
data = pd.read_csv("CCSU_Fall_2026_Academic_Calendar.csv")
lb = Label(window, justify="left", bg="light blue",
           fg="black", anchor="w", font=("Arial", 9))
lb.place(x=15, y=210)

# Button 1: Calendar
def calendar():
    df = pd.DataFrame(data, columns=["CalendarDate"])
    selected_rows = df[~df["CalendarDate"].isnull()]
    lb.config(text=selected_rows.to_string(index=False))

# Button 2: Buildings
def building():
    df = pd.DataFrame(data, columns=["Buildings"])
    selected_rows = df[~df["Buildings"].isnull()]
    lb.config(text=selected_rows.to_string(index=False))

# Button 3: Faculty
def faculty():
    df = pd.DataFrame(data, columns=["FacultyName"])
    selected_rows = df[~df["FacultyName"].isnull()]
    lb.config(text=selected_rows.to_string(index=False))


# Button 4: School of Business
def school_of_business():
    business = (
        "School of Business Departments:\n"
        "- Accounting\n"
        "- Finance\n"
        "- Management & Organization\n"
        "- Marketing\n"
        "- Management Information Systems (MIS)\n"
        "- Business Analytics"
    )
    lb.config(text=business)


# Button 5: MIS Department
def mis_department():
    courses = (
        "MIS Department Core Courses:\n"
        "- Intro to MIS\n"
        "- Database Management\n"
        "- Systems Analysis & Design\n"
        "- Business Analytics / Data Visualization\n"
        "- Network & Information Security\n"
        "- Project Management\n"
        "- Python for Business Applications"
    )
    lb.config(text=courses)


button1 = Button(window, text="Calendar",
                 command=calendar, bg="navy", fg="black")
button1.place(x=50, y=115)

button2 = Button(window, text="Buildings",
                 command=building, bg="navy", fg="black")
button2.place(x=180, y=115)

button3 = Button(window, text="Faculty",
                 command=faculty, bg="navy", fg="black")
button3.place(x=310, y=115)

button4 = Button(window, text="School of Business",
                 command=school_of_business, bg="navy", fg="black")
button4.place(x=75, y=155)

button5 = Button(window, text="MIS Department",
                 command=mis_department, bg="navy", fg="black" )
button5.place(x=260, y=155)

# Start the program
window.mainloop()