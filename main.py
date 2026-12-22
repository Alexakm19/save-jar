import tkinter as tk
from tkinter import ttk, messagebox
import json, os

FILE = "jar_data.json"
GOAL = 500  # Change this to your goal

if os.path.exists(FILE):
    with open(FILE) as f: data = json.load(f)
else:
    data = {"total": 0, "history": []}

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

def update():
    total_label.config(text=f"R{data['total']} / R{GOAL}")
    percent = min(100, int(data["total"] / GOAL * 100))
    progress["value"] = percent
    percent_label.config(text=f"{percent}% to your goal")
    history_box.delete(0, tk.END)
    for item in reversed(data["history"][-8:]):
        history_box.insert(tk.END, item)
    if data["total"] >= GOAL:
        percent_label.config(text="GOAL REACHED! You did it!")

root = tk.Tk()
root.title("Saver Jar Pro")
root.geometry("340x540")
root.resizable(False, False)

tk.Label(root, text="💰 SAVER JAR PRO", font=("Arial", 16, "bold")).pack(pady=10)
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

tk.Label(root, text="Recent saves:", font=("Arial", 10, "bold")).pack(pady=(10,2))
history_box = tk.Listbox(root, width=40, height=8); history_box.pack()

update()
root.mainloop()