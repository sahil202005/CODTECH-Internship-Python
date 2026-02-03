from tkinter import *
import pandas as pd
from fpdf import FPDF
from datetime import datetime

# ---------------- LOAD DATA ---------------- #
CSV_FILE = "attendance_custom_students_2024.csv"

df = pd.read_csv(CSV_FILE)
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()

# ---------------- PDF FUNCTION ---------------- #
def generate_pdf():
    month = month_var.get()

    month_data = df[df["Month"] == month]

    if month_data.empty:
        return

    # -------- Overall Summary --------
    summary = month_data.groupby("Status").size().to_dict()
    present = summary.get("Present", 0)
    absent = summary.get("Absent", 0)
    total = present + absent
    percentage = (present / total) * 100 if total else 0

    # -------- Student-wise Attendance --------
    student_att = (
        month_data.groupby(["Name", "Status"])
        .size()
        .unstack(fill_value=0)
    )

    student_att["Total"] = student_att.sum(axis=1)
    student_att["Attendance %"] = (
        student_att.get("Present", 0) / student_att["Total"]
    ) * 100

    low_attendance = student_att[student_att["Attendance %"] < 50]

    # -------- PDF --------
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Title
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "MONTHLY ATTENDANCE REPORT", ln=True, align="C")

    pdf.ln(5)

    # Info
    pdf.set_font("Arial", size=11)
    pdf.cell(0, 8, f"Month: {month}", ln=True)
    pdf.cell(0, 8, "Academic Year: 2024", ln=True)
    pdf.cell(0, 8, f"Generated On: {datetime.now().strftime('%d %B %Y')}", ln=True)

    pdf.ln(5)

    # Paragraph
    pdf.multi_cell(
        0,
        8,
        f"This report presents the attendance analysis for the month of {month}. "
        "The data is automatically processed from a yearly attendance record "
        "to identify attendance trends and irregularities."
    )

    pdf.ln(5)

    # -------- Summary Table --------
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "Attendance Summary", ln=True)

    pdf.set_font("Arial", size=11)
    pdf.cell(60, 8, "Present Records", border=1)
    pdf.cell(60, 8, str(present), border=1, ln=True)

    pdf.cell(60, 8, "Absent Records", border=1)
    pdf.cell(60, 8, str(absent), border=1, ln=True)

    pdf.cell(60, 8, "Overall Attendance %", border=1)
    pdf.cell(60, 8, f"{percentage:.2f}%", border=1, ln=True)

    pdf.ln(8)

    # -------- Low Attendance Section --------
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "Students with Attendance Below 50%", ln=True)

    pdf.set_font("Arial", "B", 10)
    pdf.cell(90, 8, "Student Name", border=1)
    pdf.cell(40, 8, "Attendance %", border=1, ln=True)

    pdf.set_font("Arial", size=10)

    if low_attendance.empty:
        pdf.cell(0, 8, "No students found with attendance below 50%.", ln=True)
    else:
        for name, row in low_attendance.iterrows():
            pdf.cell(90, 8, name, border=1)
            pdf.cell(40, 8, f"{row['Attendance %']:.2f}%", border=1, ln=True)

    # -------- Detailed Table --------
    pdf.ln(8)
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 8, "Detailed Attendance Records", ln=True)

    pdf.set_font("Arial", "B", 10)
    pdf.cell(40, 8, "Date", border=1)
    pdf.cell(70, 8, "Student Name", border=1)
    pdf.cell(40, 8, "Status", border=1, ln=True)

    pdf.set_font("Arial", size=9)

    for _, row in month_data.iterrows():
        pdf.cell(40, 8, row["Date"].strftime("%Y-%m-%d"), border=1)
        pdf.cell(70, 8, row["Name"], border=1)
        pdf.cell(40, 8, row["Status"], border=1, ln=True)

    file_name = f"Attendance_Report_{month}.pdf"
    pdf.output(file_name)

# ---------------- GUI ---------------- #
window = Tk()
window.title("Monthly Attendance PDF Generator")
window.geometry("400x200")

Label(window, text="Select Month", font=("Arial", 12)).pack(pady=10)

months = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

month_var = StringVar(value=months[0])

OptionMenu(window, month_var, *months).pack(pady=10)

Button(
    window,
    text="Generate PDF Report",
    command=generate_pdf,
    padx=15,
    pady=8
).pack(pady=20)

window.mainloop()
