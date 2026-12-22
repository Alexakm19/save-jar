import tkinter as tk
from tkinter import ttk, messagebox
import json, os

FILE = "jar_data.json"

if os.path.exists(FILE):
    with open(FILE) as f: data = json.load(f)
    if "goal" not in data:
        data["goal"] = 500
else:
    data = {"total": 0, "history": [], "goal": 500}

def save():
    with open(FILE, "w") as f: json.dump(data, f)

def add_money(amount, reason):
    data["total"] += amount
    data["history"].append(f"+R{amount} - {reason}")
    save(); update()

def add_custom():
    try:
        add_money(int(amount_entry.get()), reason_entry.get() or "Skipped it")
        amount_entry.delete(0, tk.END); reason_entry.delete(0, tk.END)
    except:
        messagebox.showerror("Error", "Amount must be a number")

def clear_jar():
    if messagebox.askyesno("Clear Jar", "Are you sure you want to reset your jar to R0?"):
        data["total"] = 0
        data["history"] = []
        save()
        update()

def set_goal():
    try:
        new_goal = int(goal_entry.get())
        if new_goal <= 0:
            return
        data["goal"] = new_goal
        save()
        update()
        goal_entry.delete(0, tk.END)
        goal_entry.insert(0, str(new_goal))
    except:
        messagebox.showerror("Error", "Goal must be a number like 500")

def update():
    total_label.config(text=f"R{data['total']} / R{data['goal']}")
    percent = min(100, int(data["total"] / data["goal"] * 100))
    progress["value"] = percent
    percent_label.config(text=f"{percent}% to your goal")
    history_box.delete(0, tk.END)
    for item in reversed(data["history"][-8:]):
        history_box.insert(tk.END, item)
    if data["total"] >= data["goal"]:
        percent_label.config(text="GOAL REACHED! You did it!")

root = tk.Tk()
root.title("Saver Jar Pro")
root.geometry("340x540")
root.resizable(False, False)

goal_frame = tk.Frame(root)
goal_frame.pack(pady=5)

tk.Label(goal_frame, text="Goal: R").pack(side=tk.LEFT)
goal_entry = tk.Entry(goal_frame, width=10)
goal_entry.pack(side=tk.LEFT)
goal_entry.insert(0, str(data["goal"]))
tk.Button(goal_frame, text="SET", command=set_goal).pack(side=tk.LEFT, padx=5)

tk.Label(root, text="💰 SAVER JAR", font=("Arial", 16, "bold")).pack(pady=10)
total_label = tk.Label(root, text="R0 / R500", font=("Arial", 28, "bold"), fg="green")
total_label.pack()

progress = ttk.Progressbar(root, length=280, maximum=100)
progress.pack(pady=5)
percent_label = tk.Label(root, text="0% to your goal")
percent_label.pack(pady=5)

tk.Button(root, text="🍦 No Ice Cream  +R20", width=30, command=lambda: add_money(20, "No ice cream")).pack(pady=2)
tk.Button(root, text="🥤 No Cold Drink  +R18", width=30, command=lambda: add_money(18, "No cold drink")).pack(pady=2)
tk.Button(root, text="🍔 No Takeaway  +R65", width=30, command=lambda: add_money(65, "No takeaway")).pack(pady=2)
tk.Button(root, text="🍫 No Chocolate  +R15", width=30, command=lambda: add_money(15, "No chocolate")).pack(pady=2)

tk.Label(root, text="Custom save:", font=("Arial", 10, "bold")).pack(pady=(15,2))
reason_entry = tk.Entry(root, width=32); reason_entry.pack()
reason_entry.insert(0, "What did you skip?")
amount_entry = tk.Entry(root, width=32); amount_entry.pack(pady=2)
amount_entry.insert(0, "20")
tk.Button(root, text="ADD TO JAR", bg="green", fg="white", width=30, command=add_custom).pack(pady=5)

tk.Button(root, text="CLEAR JAR", bg="red", fg="white", width=30, command=clear_jar).pack(pady=2)

tk.Label(root, text="Recent saves:", font=("Arial", 10, "bold")).pack(pady=(10,2))
history_box = tk.Listbox(root, width=40, height=8); history_box.pack()

update()
root.mainloop()