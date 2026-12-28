
import tkinter as tk
from tkinter import messagebox
import csv
import os
from datetime import datetime

FILE_NAME = "bmi_history.csv"

def save_record(name, weight, height, bmi, category):
    try:
        file_exists = os.path.exists(FILE_NAME)

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Date", "Name", "Weight", "Height", "BMI", "Category"
                ])

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                name, weight, height, f"{bmi:.2f}", category
            ])

    except OSError as error:
        messagebox.showerror("File Error", str(error))

def calculate_bmi():
    try:
        name = name_entry.get().strip()
        weight = float(weight_entry.get())
        height_cm = float(height_entry.get())

        if not name:
            messagebox.showerror("Input Error", "Please enter your name.")
            return

        if weight <= 0 or height_cm <= 0:
            messagebox.showerror("Input Error", "Values must be positive.")
            return

        height_m = height_cm / 100
        bmi = weight / (height_m ** 2)

        if bmi < 18.5:
            category = "Underweight"
            color = "#38bdf8"
        elif bmi < 25:
            category = "Normal Weight"
            color = "#22c55e"
        elif bmi < 30:
            category = "Overweight"
            color = "#f59e0b"
        else:
            category = "Obese"
            color = "#ef4444"

        result_value.config(text=f"{bmi:.2f}", fg=color)
        result_category.config(text=category, fg=color)
        result_name.config(text=f"Result for {name}")

        save_record(name, weight, height_cm, bmi, category)

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numbers for weight and height."
        )

def clear_fields():
    name_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_value.config(text="--", fg="white")
    result_category.config(text="Enter your details", fg="#94a3b8")
    result_name.config(text="")

def view_history():
    history_window = tk.Toplevel(root)
    history_window.title("BMI History")
    history_window.geometry("850x450")
    history_window.configure(bg="#0f172a")

    tk.Label(
        history_window,
        text="BMI HISTORY",
        font=("Arial", 24, "bold"),
        bg="#0f172a", fg="#38bdf8"
    ).pack(pady=20)

    content = tk.Text(
        history_window,
        font=("Consolas", 11),
        bg="#1e293b", fg="white",
        width=95, height=15
    )
    content.pack(padx=20, pady=10)

    try:
        if not os.path.exists(FILE_NAME):
            content.insert(tk.END, "No BMI records available yet.")
        else:
            with open(FILE_NAME, "r", newline="") as file:
                reader = csv.reader(file)
                for row in reader:
                    content.insert(tk.END, " | ".join(row) + "\n")

        content.config(state="disabled")

    except OSError as error:
        messagebox.showerror("File Error", str(error))

root = tk.Tk()
root.title("BMI Calculator")
root.geometry("700x850")
root.configure(bg="#0f172a")
root.state("zoomed")

tk.Label(
    root, text="BMI CALCULATOR",
    font=("Arial", 30, "bold"),
    bg="#0f172a", fg="#38bdf8"
).pack(pady=(25, 5))

tk.Label(
    root, text="Check your Body Mass Index",
    font=("Arial", 14),
    bg="#0f172a", fg="#cbd5e1"
).pack(pady=(0, 15))

card = tk.Frame(root, bg="#1e293b", padx=40, pady=25)
card.pack(pady=10)

def create_field(label):
    tk.Label(
        card, text=label,
        font=("Arial", 13, "bold"),
        bg="#1e293b", fg="white"
    ).pack(anchor="w", pady=(8, 5))

    entry = tk.Entry(
        card, font=("Arial", 14),
        width=28, bg="#334155",
        fg="white", insertbackground="white",
        relief="flat"
    )
    entry.pack(ipady=7, pady=(0, 8))
    return entry

name_entry = create_field("Your Name")
weight_entry = create_field("Weight (kg)")
height_entry = create_field("Height (cm)")

tk.Button(
    card, text="CALCULATE BMI",
    command=calculate_bmi,
    font=("Arial", 12, "bold"),
    bg="#2563eb", fg="white",
    relief="flat", cursor="hand2",
    pady=10
).pack(fill="x", pady=5)

tk.Button(
    card, text="CLEAR",
    command=clear_fields,
    font=("Arial", 12, "bold"),
    bg="#475569", fg="white",
    relief="flat", cursor="hand2",
    pady=8
).pack(fill="x", pady=5)

tk.Button(
    card, text="VIEW BMI HISTORY",
    command=view_history,
    font=("Arial", 12, "bold"),
    bg="#0891b2", fg="white",
    relief="flat", cursor="hand2",
    pady=10
).pack(fill="x", pady=5)

result_frame = tk.Frame(root, bg="#1e293b", padx=40, pady=20)
result_frame.pack(pady=15)

result_name = tk.Label(
    result_frame, text="",
    font=("Arial", 12),
    bg="#1e293b", fg="#cbd5e1"
)
result_name.pack()

tk.Label(
    result_frame, text="YOUR BMI RESULT",
    font=("Arial", 13, "bold"),
    bg="#1e293b", fg="#cbd5e1"
).pack(pady=5)

result_value = tk.Label(
    result_frame, text="--",
    font=("Arial", 34, "bold"),
    bg="#1e293b", fg="white"
)
result_value.pack(pady=5)

result_category = tk.Label(
    result_frame, text="Enter your details",
    font=("Arial", 15, "bold"),
    bg="#1e293b", fg="#94a3b8"
)
result_category.pack()

tk.Label(
    root, text="Developed using Python and Tkinter",
    font=("Arial", 10),
    bg="#0f172a", fg="#64748b"
).pack(side="bottom", pady=10)

root.mainloop()
