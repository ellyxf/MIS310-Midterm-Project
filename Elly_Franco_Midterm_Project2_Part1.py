#Project 2 Part 1

from tkinter import *
from PIL import ImageTk, Image
import pandas as pd

# Window setup
window = Tk()
window.title("CCSU Mobile App")
window.geometry("750x700")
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

# Display logo at the top-left
logoLabel = Label(window, image=logo, bg="light blue")
logoLabel.place(x=1, y=1)

# Read the CSV file
data = pd.read_csv("CCSU_Fall_2026_Academic_Calendar.csv")

# Label used to display the results
lb = Label(window, justify="left", bg="light blue",
           fg="black", anchor="w", font=("Arial", 9))
lb.place(x=15, y=150)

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


# Create the three buttons
button1 = Button(window, text="Calendar", command=calendar, bg="light green")
button1.place(x=50, y=115)

button2 = Button(window, text="Buildings", command=building, bg="light green")
button2.place(x=180, y=115)

button3 = Button(window, text="Faculty", command=faculty, bg="light green")
button3.place(x=310, y=115)

window.mainloop()