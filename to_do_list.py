import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import random
import os

TASK_FILE = "tasks.txt"

# ---------------- MAIN WINDOW ---------------- #

root = tk.Tk()
root.title("Smart To-Do List")
root.geometry("900x700")
root.configure(bg="#0f172a")

# ---------------- COLORS ---------------- #

BG = "#0f172a"
CARD = "#1e293b"
TEXT = "#f8fafc"
ACCENT = "#38bdf8"

# ---------------- QUOTES ---------------- #

quotes = [
    "Small progress is still progress.",
    "Focus on progress, not perfection.",
    "Success starts with completing one task.",
    "Stay consistent and keep moving forward.",
    "Done is better than perfect."
]

# ---------------- FUNCTIONS ---------------- #

def save_tasks():
    with open(TASK_FILE, "w", encoding="utf-8") as f:
        for i in range(task_listbox.size()):
            f.write(task_listbox.get(i) + "\n")

def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r", encoding="utf-8") as f:
            for line in f:
                task_listbox.insert(tk.END, line.strip())

def add_task():
    task = task_entry.get().strip()
    due = due_entry.get().strip()
    priority = priority_var.get()

    if task == "":
        messagebox.showwarning("Warning", "Enter a task")
        return

    emoji = {
        "High": "🔴",
        "Medium": "🟡",
        "Low": "🟢"
    }[priority]

    text = f"{emoji} [{priority.upper()}] {task} | Due: {due}"

    task_listbox.insert(tk.END, text)

    task_entry.delete(0, tk.END)
    due_entry.delete(0, tk.END)

    save_tasks()
    update_stats()

def delete_task():
    try:
        selected = task_listbox.curselection()[0]
        task_listbox.delete(selected)

        save_tasks()
        update_stats()

    except:
        messagebox.showwarning("Warning", "Select a task")

def complete_task():
    try:
        selected = task_listbox.curselection()[0]
        task = task_listbox.get(selected)

        if not task.startswith("✅"):
            task_listbox.delete(selected)
            task_listbox.insert(selected, "✅ " + task)

        save_tasks()
        update_stats()

    except:
        messagebox.showwarning("Warning", "Select a task")

def update_stats():

    total = task_listbox.size()

    completed = 0

    for i in range(total):
        if task_listbox.get(i).startswith("✅"):
            completed += 1

    pending = total - completed

    stats_label.config(
        text=f"📋 Total: {total}   ✅ Completed: {completed}   ⏳ Pending: {pending}"
    )

    if total > 0:
        percent = (completed / total) * 100
    else:
        percent = 0

    progress["value"] = percent

    if completed >= 100:
        achievement_label.config(text="🥇 Achievement: 100 Tasks Completed")
    elif completed >= 50:
        achievement_label.config(text="🥈 Achievement: 50 Tasks Completed")
    elif completed >= 10:
        achievement_label.config(text="🏆 Achievement: 10 Tasks Completed")
    else:
        achievement_label.config(text="")

def search_task():
    keyword = search_entry.get().lower()

    for i in range(task_listbox.size()):

        task = task_listbox.get(i).lower()

        if keyword in task:
            task_listbox.selection_clear(0, tk.END)
            task_listbox.selection_set(i)
            task_listbox.activate(i)
            task_listbox.see(i)
            break

def clear_all():

    confirm = messagebox.askyesno(
        "Confirm",
        "Delete all tasks?"
    )

    if confirm:
        task_listbox.delete(0, tk.END)

        save_tasks()
        update_stats()

def sort_tasks():

    tasks = list(task_listbox.get(0, tk.END))

    high = []
    medium = []
    low = []

    for task in tasks:

        if "HIGH" in task:
            high.append(task)

        elif "MEDIUM" in task:
            medium.append(task)

        else:
            low.append(task)

    task_listbox.delete(0, tk.END)

    for task in high + medium + low:
        task_listbox.insert(tk.END, task)

    save_tasks()

def export_report():

    filename = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if filename:

        with open(filename, "w", encoding="utf-8") as f:

            f.write("SMART TODO REPORT\n")
            f.write("=" * 40 + "\n\n")

            for i in range(task_listbox.size()):
                f.write(task_listbox.get(i) + "\n")

        messagebox.showinfo(
            "Success",
            "Report Exported Successfully"
        )

# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="📝 SMART TO-DO LIST",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=ACCENT
)

title.pack(pady=10)

# ---------------- DATE ---------------- #

today = datetime.now().strftime("%A, %d %B %Y")

date_label = tk.Label(
    root,
    text=today,
    font=("Arial", 12),
    bg=BG,
    fg="lightblue"
)

date_label.pack()

# ---------------- QUOTE ---------------- #

quote_label = tk.Label(
    root,
    text=random.choice(quotes),
    font=("Arial", 11, "italic"),
    bg=BG,
    fg="white"
)

quote_label.pack(pady=10)

# ---------------- INPUT FRAME ---------------- #

input_frame = tk.Frame(root, bg=BG)
input_frame.pack(pady=10)

task_entry = tk.Entry(
    input_frame,
    width=30,
    font=("Arial", 12)
)
task_entry.grid(row=0, column=0, padx=5)

priority_var = tk.StringVar(value="Medium")

priority_menu = ttk.Combobox(
    input_frame,
    textvariable=priority_var,
    values=["High", "Medium", "Low"],
    width=10
)
priority_menu.grid(row=0, column=1, padx=5)

due_entry = tk.Entry(
    input_frame,
    width=15
)
due_entry.insert(0, "DD/MM/YYYY")
due_entry.grid(row=0, column=2, padx=5)

tk.Button(
    input_frame,
    text="Add Task",
    bg="#22c55e",
    fg="white",
    command=add_task
).grid(row=0, column=3, padx=5)

# ---------------- SEARCH ---------------- #

search_frame = tk.Frame(root, bg=BG)
search_frame.pack(pady=10)

search_entry = tk.Entry(search_frame, width=30)
search_entry.pack(side=tk.LEFT)

tk.Button(
    search_frame,
    text="Search",
    command=search_task
).pack(side=tk.LEFT, padx=5)

# ---------------- TASK LIST ---------------- #

frame = tk.Frame(root)
frame.pack(pady=10)

scrollbar = tk.Scrollbar(frame)

task_listbox = tk.Listbox(
    frame,
    width=90,
    height=15,
    font=("Arial", 11),
    bg=CARD,
    fg=TEXT,
    selectbackground=ACCENT,
    yscrollcommand=scrollbar.set
)

scrollbar.config(command=task_listbox.yview)

scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
task_listbox.pack()

# ---------------- BUTTONS ---------------- #

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Complete",
    bg="#3b82f6",
    fg="white",
    command=complete_task
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Delete",
    bg="#ef4444",
    fg="white",
    command=delete_task
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Sort Priority",
    command=sort_tasks
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="Clear All",
    command=clear_all
).grid(row=0, column=3, padx=5)

tk.Button(
    button_frame,
    text="Export Report",
    command=export_report
).grid(row=0, column=4, padx=5)

# ---------------- STATS ---------------- #

stats_label = tk.Label(
    root,
    text="",
    bg=BG,
    fg="white",
    font=("Arial", 12)
)

stats_label.pack(pady=10)

progress = ttk.Progressbar(
    root,
    orient="horizontal",
    length=500,
    mode="determinate"
)

progress.pack(pady=10)

achievement_label = tk.Label(
    root,
    text="",
    bg=BG,
    fg="gold",
    font=("Arial", 12, "bold")
)

achievement_label.pack()

# ---------------- LOAD DATA ---------------- #

load_tasks()
update_stats()

# ---------------- START ---------------- #

root.mainloop()