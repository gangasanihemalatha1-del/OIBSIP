
import tkinter as tk
from tkinter import ttk, messagebox
import secrets
import string

# COLORS
BG = "#101426"
CARD = "#1B2340"
INPUT = "#252F50"
PURPLE = "#8B5CF6"
BLUE = "#3B82F6"
GREEN = "#22C55E"
WHITE = "#F8FAFC"
MUTED = "#94A3B8"

# MAIN WINDOW
root = tk.Tk()
root.title("Secure Password Studio")
root.configure(bg=BG)
root.state("zoomed")
root.minsize(600, 650)

history = []
password_visible = False

# SCROLLABLE MAIN AREA
canvas = tk.Canvas(root, bg=BG, highlightthickness=0)
scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

main = tk.Frame(canvas, bg=BG)
window_id = canvas.create_window((0, 0), window=main, anchor="n")

def update_scroll(event=None):
    canvas.configure(scrollregion=canvas.bbox("all"))

def resize_main(event):
    canvas.itemconfigure(window_id, width=event.width)
    canvas.coords(window_id, event.width / 2, 0)

main.bind("<Configure>", update_scroll)
canvas.bind("<Configure>", resize_main)

def mouse_scroll(event):
    canvas.yview_scroll(int(-event.delta / 120), "units")

canvas.bind_all("<MouseWheel>", mouse_scroll)

# HELPER
def label(parent, text, size=11, color=WHITE, bold=False):
    return tk.Label(
        parent,
        text=text,
        font=("Segoe UI", size, "bold" if bold else "normal"),
        bg=parent["bg"],
        fg=color
    )

def copy_text(text):
    root.clipboard_clear()
    root.clipboard_append(text)
    root.update()

# HEADER
header = tk.Frame(main, bg=BG)
header.pack(fill="x", padx=40, pady=25)

label(
    header,
    "✦  SECURE PASSWORD STUDIO",
    25, WHITE, True
).pack(anchor="w")

label(
    header,
    "Create powerful passwords. Protect your digital world.",
    12, MUTED
).pack(anchor="w", pady=5)

# CONFIGURATION CARD
card = tk.Frame(main, bg=CARD)
card.pack(fill="x", padx=40, pady=12)

label(
    card, "PASSWORD CONFIGURATION",
    15, "#C4B5FD", True
).pack(anchor="w", padx=25, pady=(25, 15))

label(card, "Password Length", 12, WHITE, True).pack(anchor="w", padx=25)

length_var = tk.IntVar(value=16)

length_value = label(card, "16 characters", 12, "#A78BFA", True)
length_value.pack(anchor="e", padx=25)

def change_length(value):
    length_value.config(text=f"{int(float(value))} characters")

slider = tk.Scale(
    card,
    from_=8, to=64,
    orient="horizontal",
    variable=length_var,
    command=change_length,
    bg=CARD,
    fg=WHITE,
    troughcolor=INPUT,
    activebackground=PURPLE,
    highlightthickness=0,
    showvalue=False
)
slider.pack(fill="x", padx=25, pady=8)

label(card, "SELECT CHARACTER TYPES", 12, WHITE, True).pack(
    anchor="w", padx=25, pady=(20, 12)
)

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

options = [
    ("UPPERCASE ABC", upper_var, "#60A5FA"),
    ("lowercase abc", lower_var, "#A78BFA"),
    ("NUMBERS 123", number_var, "#34D399"),
    ("SYMBOLS #$@", symbol_var, "#FBBF24")
]

option_frame = tk.Frame(card, bg=CARD)
option_frame.pack(fill="x", padx=20)

for i, (name, variable, color) in enumerate(options):
    box = tk.Frame(option_frame, bg=INPUT)
    box.grid(row=0, column=i, padx=5, pady=5, sticky="ew")
    option_frame.columnconfigure(i, weight=1)

    tk.Checkbutton(
        box,
        text=name,
        variable=variable,
        bg=INPUT,
        fg=color,
        selectcolor=CARD,
        activebackground=INPUT,
        activeforeground=WHITE,
        font=("Segoe UI", 9, "bold")
    ).pack(padx=5, pady=12)

exclude_var = tk.BooleanVar(value=False)

tk.Checkbutton(
    card,
    text="Exclude ambiguous characters (O, 0, I, l, 1)",
    variable=exclude_var,
    bg=CARD,
    fg=MUTED,
    selectcolor=INPUT,
    activebackground=CARD,
    activeforeground=WHITE,
    font=("Segoe UI", 10)
).pack(anchor="w", padx=25, pady=20)

# PASSWORD RESULT CARD
result = tk.Frame(main, bg=CARD)
result.pack(fill="x", padx=40, pady=12)

label(
    result, "YOUR GENERATED PASSWORD",
    14, "#C4B5FD", True
).pack(anchor="w", padx=25, pady=(22, 12))

password_var = tk.StringVar()

password_entry = tk.Entry(
    result,
    textvariable=password_var,
    font=("Consolas", 17, "bold"),
    bg=INPUT,
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat",
    show="*",
    justify="center"
)
password_entry.pack(fill="x", padx=25, ipady=15)

def toggle_password():
    global password_visible
    password_visible = not password_visible

    password_entry.config(show="" if password_visible else "*")
    show_button.config(text="HIDE" if password_visible else "SHOW")

show_button = tk.Button(
    result,
    text="SHOW",
    command=toggle_password,
    bg=INPUT,
    fg="#A78BFA",
    relief="flat",
    font=("Segoe UI", 9, "bold")
)
show_button.pack(anchor="e", padx=25, pady=8)

# STRENGTH
strength_label = label(
    result, "Waiting for password",
    11, MUTED, True
)
strength_label.pack(anchor="w", padx=25, pady=(10, 5))

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Strength.Horizontal.TProgressbar",
    troughcolor=INPUT,
    background=GREEN
)

strength_bar = ttk.Progressbar(
    result,
    style="Strength.Horizontal.TProgressbar",
    maximum=100
)
strength_bar.pack(fill="x", padx=25, pady=(0, 20))

# STATUS
status = label(result, "Ready to generate your password.", 10, MUTED)
status.pack(pady=5)

# HISTORY
history_card = tk.Frame(main, bg=CARD)
history_card.pack(fill="x", padx=40, pady=12)

label(
    history_card, "RECENT PASSWORDS  |  LAST 5",
    14, "#C4B5FD", True
).pack(anchor="w", padx=25, pady=18)

history_box = tk.Listbox(
    history_card,
    height=5,
    bg=INPUT,
    fg=WHITE,
    selectbackground=PURPLE,
    font=("Consolas", 11),
    relief="flat",
    highlightthickness=0
)
history_box.pack(fill="x", padx=25)

# FUNCTIONS
def calculate_strength(password):
    score = 0

    if len(password) >= 12:
        score += 1
    if len(password) >= 16:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score >= 5:
        return "STRONG", 100, GREEN
    elif score >= 3:
        return "MEDIUM", 60, "#F59E0B"
    return "WEAK", 30, "#EF4444"

def update_history():
    history_box.delete(0, tk.END)
    for i, password in enumerate(history, 1):
        history_box.insert(tk.END, f"{i}.  {password}")

def generate_password():
    try:
        length = int(length_var.get())
    except (ValueError, tk.TclError):
        messagebox.showerror("Error", "Enter a valid password length.")
        return

    selected = []

    if upper_var.get():
        selected.append(string.ascii_uppercase)
    if lower_var.get():
        selected.append(string.ascii_lowercase)
    if number_var.get():
        selected.append(string.digits)
    if symbol_var.get():
        selected.append(string.punctuation)

    if not 8 <= length <= 64:
        messagebox.showerror("Error", "Length must be between 8 and 64.")
        return

    if len(selected) < 2:
        messagebox.showwarning(
            "Selection Required",
            "Select at least two character types."
        )
        return

    if exclude_var.get():
        ambiguous = "O0Il1"
        selected = [
            "".join(c for c in group if c not in ambiguous)
            for group in selected
        ]

    if any(not group for group in selected):
        messagebox.showerror("Error", "Character selection is empty.")
        return

    all_chars = "".join(selected)

    chars = [secrets.choice(group) for group in selected]
    chars += [
        secrets.choice(all_chars)
        for _ in range(length - len(chars))
    ]

    secrets.SystemRandom().shuffle(chars)
    password = "".join(chars)

    password_var.set(password)
    global password_visible
    password_visible = False
    password_entry.config(show="*")
    show_button.config(text="SHOW")

    strength, value, color = calculate_strength(password)
    strength_label.config(text=f"{strength} PASSWORD", fg=color)
    strength_bar["value"] = value

    copy_text(password)
    status.config(text="✓ Generated and copied to clipboard!", fg=GREEN)

    history.insert(0, password)
    del history[5:]
    update_history()

def copy_password():
    password = password_var.get()
    if not password:
        messagebox.showwarning("No Password", "Generate a password first.")
        return

    copy_text(password)
    status.config(text="✓ Password copied!", fg=GREEN)

def copy_history():
    selection = history_box.curselection()
    if not selection:
        messagebox.showwarning("Select Password", "Select a history item.")
        return

    copy_text(history[selection[0]])
    status.config(text="✓ History password copied!", fg=GREEN)

def clear_history():
    history.clear()
    update_history()
    status.config(text="History cleared.", fg=MUTED)

# BUTTONS
buttons = tk.Frame(result, bg=CARD)
buttons.pack(fill="x", padx=25, pady=15)

tk.Button(
    buttons,
    text="✦ GENERATE PASSWORD",
    command=generate_password,
    bg=PURPLE,
    fg=WHITE,
    activebackground="#7C3AED",
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    cursor="hand2",
    pady=14
).pack(side="left", fill="x", expand=True, padx=5)

tk.Button(
    buttons,
    text="COPY PASSWORD",
    command=copy_password,
    bg=BLUE,
    fg=WHITE,
    activebackground="#2563EB",
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    cursor="hand2",
    pady=14
).pack(side="left", fill="x", expand=True, padx=5)

history_buttons = tk.Frame(history_card, bg=CARD)
history_buttons.pack(fill="x", padx=25, pady=15)

tk.Button(
    history_buttons,
    text="COPY SELECTED",
    command=copy_history,
    bg=INPUT,
    fg=WHITE,
    relief="flat",
    cursor="hand2",
    padx=15,
    pady=9
).pack(side="left")

tk.Button(
    history_buttons,
    text="CLEAR HISTORY",
    command=clear_history,
    bg=INPUT,
    fg="#F87171",
    relief="flat",
    cursor="hand2",
    padx=15,
    pady=9
).pack(side="right")

label(
    main,
    "SECURE  •  PRIVATE  •  POWERED BY PYTHON SECRETS",
    10, MUTED
).pack(pady=20)

root.mainloop()
