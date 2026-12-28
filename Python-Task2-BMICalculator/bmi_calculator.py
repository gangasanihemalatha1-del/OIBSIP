

import tkinter as tk
from tkinter import messagebox, Toplevel
import csv
import os
from datetime import datetime

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

FILE_NAME = "bmi_history.csv"

# Colors
BG = "#0B132B"
CARD = "#1C2541"
ACCENT = "#5BC0BE"
WHITE = "#FFFFFF"
LIGHT = "#D9E2F1"

# Create CSV file if it does not exist or is empty
def initialize_csv():
    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Name", "Weight", "Height", "BMI", "Category"])


def save_record(name, weight, height, bmi, category):
    initialize_csv()

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            name, weight, height, round(bmi, 2), category
        ])


def calculate_bmi():
    name = name_entry.get().strip()
    weight_text = weight_entry.get().strip()
    height_text = height_entry.get().strip()

    if not name or not weight_text or not height_text:
        messagebox.showwarning("Input Error", "Please fill all fields.")
        return

    try:
        weight = float(weight_text)
        height = float(height_text)

        if weight <= 0 or height <= 0:
            messagebox.showerror("Input Error", "Weight and height must be greater than zero.")
            return

        height_m = height / 100
        bmi = weight / (height_m ** 2)

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")
        return

    if bmi < 18.5:
        category = "Underweight"
        result_color = "#F4A261"
    elif bmi < 25:
        category = "Normal Weight"
        result_color = "#2ECC71"
    elif bmi < 30:
        category = "Overweight"
        result_color = "#F39C12"
    else:
        category = "Obese"
        result_color = "#E74C3C"

    result_label.config(
        text=f"BMI: {bmi:.2f}\nCategory: {category}",
        fg=result_color
    )

    save_record(name, weight, height, bmi, category)


def clear_fields():
    name_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_label.config(text="Enter your details to calculate BMI", fg=WHITE)


def view_history():
    initialize_csv()

    history_window = Toplevel(root)
    history_window.title("BMI History")
    history_window.geometry("850x500")
    history_window.configure(bg=BG)

    tk.Label(
        history_window,
        text="BMI HISTORY",
        font=("Arial", 22, "bold"),
        bg=BG,
        fg=ACCENT
    ).pack(pady=15)

    text_box = tk.Text(
        history_window,
        font=("Consolas", 11),
        bg=CARD,
        fg=WHITE,
        width=100,
        height=22
    )
    text_box.pack(padx=20, pady=10, fill="both", expand=True)

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            text_box.insert(tk.END, " | ".join(row) + "\n")

    text_box.config(state="disabled")


def show_graph():
    initialize_csv()

    records = []
    search_name = name_entry.get().strip().lower()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                if search_name and row["Name"].strip().lower() != search_name:
                    continue

                records.append({
                    "date": row["Date"],
                    "name": row["Name"],
                    "bmi": float(row["BMI"])
                })
            except (ValueError, KeyError, TypeError):
                continue

    if not records:
        messagebox.showinfo(
            "No Data",
            "No BMI records found. Calculate BMI first."
        )
        return

    records.sort(key=lambda item: item["date"])

    graph_window = Toplevel(root)
    graph_window.title("BMI Trend Graph")
    graph_window.geometry("950x600")
    graph_window.configure(bg=BG)

    heading = "BMI TREND GRAPH"
    if search_name:
        heading += f" - {name_entry.get().strip()}"

    tk.Label(
        graph_window,
        text=heading,
        font=("Arial", 20, "bold"),
        bg=BG,
        fg=ACCENT
    ).pack(pady=12)

    figure = Figure(figsize=(9, 5), dpi=100)
    axis = figure.add_subplot(111)

    dates = [record["date"] for record in records]
    bmi_values = [record["bmi"] for record in records]

    axis.plot(
        dates,
        bmi_values,
        marker="o",
        linewidth=2,
        markersize=7,
        label="BMI"
    )

    axis.axhspan(18.5, 25, alpha=0.12, label="Normal BMI Range")

    axis.set_title("BMI Progress Over Time")
    axis.set_xlabel("Date")
    axis.set_ylabel("BMI Value")
    axis.grid(True, linestyle="--", alpha=0.5)
    axis.legend()
    axis.tick_params(axis="x", rotation=35)

    figure.tight_layout()

    canvas = FigureCanvasTkAgg(figure, master=graph_window)
    canvas.draw()
    canvas.get_tk_widget().pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )


# Main Window
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("700x850")
root.configure(bg=BG)
root.state("zoomed")

# Main Card
main_frame = tk.Frame(root, bg=CARD, padx=40, pady=30)
main_frame.pack(expand=True, padx=30, pady=30)

tk.Label(
    main_frame,
    text="BMI CALCULATOR",
    font=("Arial", 30, "bold"),
    bg=CARD,
    fg=ACCENT
).pack(pady=15)

tk.Label(
    main_frame,
    text="Calculate and Track Your Body Mass Index",
    font=("Arial", 13),
    bg=CARD,
    fg=LIGHT
).pack(pady=5)


def create_input(label_text):
    tk.Label(
        main_frame,
        text=label_text,
        font=("Arial", 13, "bold"),
        bg=CARD,
        fg=WHITE
    ).pack(anchor="w", pady=(15, 5))

    entry = tk.Entry(
        main_frame,
        font=("Arial", 14),
        width=30,
        bg="#FFFFFF",
        fg="#000000",
        relief="flat"
    )
    entry.pack(ipady=8)
    return entry


name_entry = create_input("Name")
weight_entry = create_input("Weight (kg)")
height_entry = create_input("Height (cm)")

result_label = tk.Label(
    main_frame,
    text="Enter your details to calculate BMI",
    font=("Arial", 16, "bold"),
    bg=CARD,
    fg=WHITE,
    justify="center"
)
result_label.pack(pady=25)


def create_button(text, command):
    return tk.Button(
        main_frame,
        text=text,
        command=command,
        font=("Arial", 12, "bold"),
        bg=ACCENT,
        fg=BG,
        activebackground="#3A9D9B",
        activeforeground=WHITE,
        width=27,
        relief="flat",
        cursor="hand2"
    )


create_button("CALCULATE BMI", calculate_bmi).pack(pady=7)
create_button("CLEAR", clear_fields).pack(pady=7)
create_button("VIEW BMI HISTORY", view_history).pack(pady=7)
create_button("VIEW BMI TREND GRAPH", show_graph).pack(pady=7)

tk.Label(
    main_frame,
    text="BMI Calculator | Python Tkinter Project",
    font=("Arial", 10),
    bg=CARD,
    fg=LIGHT
).pack(pady=20)

initialize_csv()
root.mainloop()

