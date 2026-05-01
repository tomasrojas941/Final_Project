import tkinter as tk
from tkinter import ttk, messagebox
import logic

def create_app():
    root = tk.Tk()
    root.title("GPA Calculator")
    root.geometry("500x500")
    root.resizable(False, False)

    courses = []

    GRADE_POINTS = {
        "A": 4.0,
        "B": 3.0,
        "C": 2.0,
        "D": 1.0,
        "F": 0.0
    }

    title = tk.Label(root, text="GPA Calculator", font=("Times New Roman", 18, "bold"))
    title.grid(row=0, column=0, columnspan=3, pady=10)

    input_frame = ttk.LabelFrame(root, text="Add Course")
    input_frame.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky="ew")

    tk.Label(input_frame, text="Course Name").grid(row=0, column=0)
    course_entry = tk.Entry(input_frame)
    course_entry.grid(row=0, column=1)

    tk.Label(input_frame, text="Course Credits").grid(row=1, column=0)
    credits_entry = tk.Entry(input_frame)
    credits_entry.grid(row=1, column=1)

    tk.Label(input_frame, text="Grade").grid(row=2, column=0)
    grade_combo = ttk.Combobox(input_frame, values=["A", "B", "C", "D", "F"], state="readonly")
    grade_combo.grid(row=2, column=1)

    course_list = tk.Listbox(root, width=55, height=10)
    course_list.grid(row=2, column=0, columnspan=3)

    result_label = tk.Label(root, text="GPA: 0.00", font=("Arial", 14))
    result_label.grid(row=4, column=0, columnspan=3)
    
#AI was used to for this part in order to understand and generate some the tk.button and the lambda.
    tk.Button(input_frame, text="Add Course",
        command=lambda: logic.add_course(
            course_entry, credits_entry, grade_combo,
            course_list, courses
        )
    ).grid(row=3, column=0, columnspan=2)

    tk.Button(root, text="Remove Selected Course",
        command=lambda: logic.remove_course(course_list, courses)
    ).grid(row=3, column=0)

    tk.Button(root, text="Calculate GPA",
        command=lambda: logic.calculate_gpa(
            courses, GRADE_POINTS, result_label
        )
    ).grid(row=3, column=2)

    return root
