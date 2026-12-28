
import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

FILE_NAME = "bmi_history.csv"

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Name", "Weight", "Height", "BMI", "Category"])


def calculate_bmi():
    name = name_entry.get().strip()

    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if not name:
            messagebox.showerror("Error", "Please enter your name")
            return

        if weight <= 0 or height <= 0:
            messagebox.showerror("Error", "Enter positive values")
            return

        bmi = weight / ((height / 100) ** 2)

        if bmi < 18.5:
            category, color = "Underweight", "#3498db"
        elif bmi < 25:
            category, color = "Normal Weight", "#2ecc71"
        elif bmi < 30:
            category, color = "Overweight", "#f39c12"
        else:
            category, color = "Obese", "#e74c3c"

        result_label.config(
            text=f"BMI: {bmi:.2f}\nCategory: {category}",
            fg=color
        )

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                name, weight, height, round(bmi, 2), category
            ])

        messagebox.showinfo("Success", "BMI record saved!")

    except ValueError:
        messagebox.showerror("Invalid Input", "Enter valid numbers")
    except OSError as error:
        messagebox.showerror("Storage Error", str(error))


def view_history():
    window = tk.Toplevel(root)
    window.title("BMI History")
    window.geometry("900x500")

    tk.Label(
        window, text="BMI HISTORY",
        font=("Arial", 22, "bold")
    ).pack(pady=15)

    columns = ("Date", "Name", "Weight", "Height", "BMI", "Category")
    tree = ttk.Treeview(window, columns=columns, show="headings")

    for column in columns:
        tree.heading(column, text=column)
        tree.column(column, width=130)

    tree.pack(fill="both", expand=True, padx=20, pady=20)

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                tree.insert("", "end", values=tuple(row[col] for col in columns))
    except (OSError, csv.Error) as error:
        messagebox.showerror("Error", str(error))


def show_graph():
    name = name_entry.get().strip()

    try:
        records = []

        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if not name or row["Name"].lower() == name.lower():
                    records.append(row)

        if not records:
            messagebox.showinfo("No Data", "Calculate BMI first!")
            return

        graph_window = tk.Toplevel(root)
        graph_window.title("BMI Trend Graph")
        graph_window.geometry("1000x650")

        figure = Figure(figsize=(10, 5), dpi=100)
        axis = figure.add_subplot(111)

        if name:
            dates = [r["Date"] for r in records]
            values = [float(r["BMI"]) for r in records]
            axis.plot(dates, values, marker="o", linewidth=2, label=name)
        else:
            users = sorted(set(r["Name"] for r in records))
            for user in users:
                user_records = [r for r in records if r["Name"] == user]
                dates = [r["Date"] for r in user_records]
                values = [float(r["BMI"]) for r in user_records]
                axis.plot(dates, values, marker="o", label=user)

        axis.axhline(y=18.5, linestyle="--", label="Underweight limit")
        axis.axhline(y=25, linestyle="--", label="Normal range limit")
        axis.set_title("BMI Trend Analysis")
        axis.set_xlabel("Date")
        axis.set_ylabel("BMI")
        axis.grid(True)
        axis.legend()
        figure.autofmt_xdate()

        canvas = FigureCanvasTkAgg(figure, master=graph_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    except (OSError, ValueError, KeyError, csv.Error) as error:
        messagebox.showerror("Graph Error", str(error))


def clear_fields():
    name_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_label.config(text="Enter your details", fg="white")


# MAIN WINDOW
root = tk.Tk()
root.title("BMI Calculator")
root.state("zoomed")
root.configure(bg="#1e272e")

# Main container
main = tk.Frame(root, bg="#1e272e")
main.pack(expand=True)

tk.Label(
    main, text="BMI CALCULATOR",
    font=("Arial", 32, "bold"),
    fg="#00cec9", bg="#1e272e"
).pack(pady=20)

tk.Label(
    main, text="Check Your Body Mass Index",
    font=("Arial", 16),
    fg="white", bg="#1e272e"
).pack(pady=10)


def create_field(label):
    tk.Label(
        main, text=label,
        font=("Arial", 15, "bold"),
        fg="white", bg="#1e272e"
    ).pack(pady=(12, 5))

    entry = tk.Entry(
        main, font=("Arial", 16),
        width=30, justify="center"
    )
    entry.pack(ipady=8)
    return entry


name_entry = create_field("Name")
weight_entry = create_field("Weight (kg)")
height_entry = create_field("Height (cm)")

result_label = tk.Label(
    main, text="Enter your details",
    font=("Arial", 22, "bold"),
    fg="white", bg="#1e272e"
)
result_label.pack(pady=25)

button_style = {
    "font": ("Arial", 14, "bold"),
    "width": 30,
    "pady": 10,
    "bd": 0,
    "cursor": "hand2"
}

tk.Button(
    main, text="CALCULATE BMI",
    command=calculate_bmi,
    bg="#00b894", fg="white",
    **button_style
).pack(pady=8)

tk.Button(
    main, text="VIEW BMI HISTORY",
    command=view_history,
    bg="#0984e3", fg="white",
    **button_style
).pack(pady=8)

tk.Button(
    main, text="VIEW BMI TREND GRAPH",
    command=show_graph,
    bg="#6c5ce7", fg="white",
    **button_style
).pack(pady=8)

tk.Button(
    main, text="CLEAR FIELDS",
    command=clear_fields,
    bg="#636e72", fg="white",
    **button_style
).pack(pady=8)

tk.Label(
    root,
    text="BMI Calculator | Python Tkinter Project",
    font=("Arial", 11),
    fg="#b2bec3", bg="#1e272e"
).pack(side="bottom", pady=15)

root.mainloop()
