import openpyxl
import PIL
import matplotlib
print("All good!")
import tkinter as tk
from tkinter import messagebox
from openpyxl import Workbook, load_workbook
import matplotlib.pyplot as plt
import os
from PIL import Image, ImageTk  # For loading JPG/PNG images

FILE_NAME = "student_db.xlsx"

# ---------- Save Data ----------
def save_data():
    try:
        name = entry_name.get()
        roll = entry_roll.get()
        tamil = int(entry_tamil.get())
        english = int(entry_english.get())
        maths = int(entry_maths.get())
        science = int(entry_science.get())
        social = int(entry_social.get())

        total = tamil + english + maths + science + social
        percentage = total / 5

        if tamil > 35 and english > 35 and maths > 35 and science > 35 and social > 35:
            result = "Pass"
        else:
            result = "Fail"

        if total >= 450:
            grade = "A"
        elif total >= 350:
            grade = "B"
        elif total >= 250:
            grade = "C"
        else:
            grade = "D"

        if not os.path.exists(FILE_NAME):
            wb = Workbook()
            ws = wb.active
            ws.append(["S.No", "Student Name", "Roll No", "Tamil", "English", "Maths", "Science", "Social Science",
                       "Total", "Result", "Grade", "Percentage"])
        else:
            wb = load_workbook(FILE_NAME)
            ws = wb.active

        row_no = ws.max_row
        ws.append([row_no, name, roll, tamil, english, maths, science, social, total, result, grade, percentage])
        wb.save(FILE_NAME)

        messagebox.showinfo("Success", f"Data saved for {name}!")

        for entry in entries:
            entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric marks!")


# ---------- Line Chart ----------
def show_line_chart():
    if not os.path.exists(FILE_NAME):
        messagebox.showerror("Error", "No data found!")
        return

    wb = load_workbook(FILE_NAME)
    ws = wb.active

    totals = []
    percentages = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        totals.append(row[8])
        percentages.append(row[11])

    plt.figure(figsize=(6, 4))
    plt.plot(totals, percentages, marker='o', linestyle='-', color='orange')
    plt.xlabel("Total Marks")
    plt.ylabel("Percentage")
    plt.title("Total Marks vs Percentage")
    plt.grid(True)
    plt.show()


# ---------- Bar Chart ----------
def show_bar_chart():
    if not os.path.exists(FILE_NAME):
        messagebox.showerror("Error", "No data found!")
        return

    name_to_search = entry_name.get().strip()
    if not name_to_search:
        messagebox.showerror("Error", "Enter the student's name to view their subject marks chart.")
        return

    wb = load_workbook(FILE_NAME)
    ws = wb.active

    subjects = ["Tamil", "English", "Maths", "Science", "Social Science"]
    marks = None

    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[1].lower() == name_to_search.lower():
            marks = [row[3], row[4], row[5], row[6], row[7]]
            break

    if marks is None:
        messagebox.showerror("Error", f"No record found for student '{name_to_search}'.")
        return

    plt.figure(figsize=(6, 4))
    plt.bar(subjects, marks, color='skyblue')
    plt.xlabel("Subjects")
    plt.ylabel("Marks")
    plt.title(f"Marks by Subject - {name_to_search}")
    plt.show()


# ---------- Tkinter GUI ----------
root = tk.Tk()
root.title("Student Marks Entry")
root.geometry("500x500")

# Load background image
bg_image = Image.open("C:\\python\\stu\\bg.jpg")  # Change to your image file
bg_image = bg_image.resize((500, 500))   # Resize to fit window
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Labels and Entries
labels = ["Student Name", "Roll No", "Tamil", "English", "Maths", "Science", "Social Science"]
entries = []

y_pos = 30
for label in labels:
    tk.Label(root, text=label, font=("Arial", 10, "bold"), bg="#ffffff").place(x=30, y=y_pos)
    entry = tk.Entry(root)
    entry.place(x=180, y=y_pos)
    entries.append(entry)
    y_pos += 40

entry_name, entry_roll, entry_tamil, entry_english, entry_maths, entry_science, entry_social = entries

# Buttons
tk.Button(root, text="Submit", command=save_data, bg="lightgreen").place(x=100, y=320)
tk.Button(root, text="Show Line Chart", command=show_line_chart, bg="lightblue").place(x=180, y=320)
tk.Button(root, text="Show Bar Chart", command=show_bar_chart, bg="lightyellow").place(x=300, y=320)

root.mainloop()
