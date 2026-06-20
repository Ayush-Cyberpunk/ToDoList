import tkinter as tk
from tkinter import messagebox
import json
import os

TASK_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as file:
            return json.load(file)
    return []

def save_tasks():
    tasks = listbox.get(0, tk.END)

    with open(TASK_FILE, "w") as file:
        json.dump(list(tasks), file)

def add_task():
    task = entry.get().strip()

    if task:
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning("Warning", "Please enter a task.")

def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task first.")

def complete_task():
    try:
        selected = listbox.curselection()[0]
        task = listbox.get(selected)

        if not task.startswith("✓ "):
            listbox.delete(selected)
            listbox.insert(selected, "✓ " + task)

        save_tasks()

    except:
        messagebox.showwarning("Warning", "Select a task first.")

root = tk.Tk()
root.title("To-Do List")
root.geometry("500x500")

title = tk.Label(root, text="To-Do List", font=("Arial", 20, "bold"))
title.pack(pady=10)

entry = tk.Entry(root, width=35, font=("Arial", 12))
entry.pack(pady=10)

add_btn = tk.Button(root, text="Add Task", width=20, command=add_task)
add_btn.pack(pady=5)

listbox = tk.Listbox(root, width=50, height=12, font=("Arial", 12))
listbox.pack(pady=10)

for task in load_tasks():
    listbox.insert(tk.END, task)

complete_btn = tk.Button(root, text="Mark Completed", width=20, command=complete_task)
complete_btn.pack(pady=5)

delete_btn = tk.Button(root, text="Delete Task", width=20, command=delete_task)
delete_btn.pack(pady=5)

root.mainloop()