from tkinter import messagebox, END

def add_course(course_entry, credits_entry, grade_combo, course_list, courses):
    try:
        name = course_entry.get().strip()
        credits_text = credits_entry.get().strip()
        grade = grade_combo.get()

        if not name or not credits_text or not grade:
            raise ValueError("All Fields Must be Filled Out")

        credits = float(credits_text)
        if credits <= 0:
            raise ValueError("Credits Must be Positive")

        courses.append((name, credits, grade))
        course_list.insert(END, f"{name} | {credits} credits | {grade}")

        course_entry.delete(0, END)
        credits_entry.delete(0, END)
        grade_combo.set("")

    except ValueError as e:
        messagebox.showerror("Input Error", str(e))


def remove_course(course_list, courses):
    try:
        selected = course_list.curselection()
        if not selected:
            raise ValueError("Select a Course to Remove")

        index = selected[0]
        course_list.delete(index)
        courses.pop(index)

    except ValueError as e:
        messagebox.showwarning("Error", str(e))


def calculate_gpa(courses, GRADE_POINTS, result_label):
    if not courses:
        messagebox.showwarning("No Data", "Add at Least One Course")
        return

    total_points = 0
    total_credits = 0

    for name, credits, grade in courses:
        total_points += GRADE_POINTS[grade] * credits
        total_credits += credits

    gpa = round(total_points / total_credits, 2)
    result_label.config(text=f"GPA: {gpa}")