import tkinter as tk
import json
import time
import os
from datetime import datetime
import matplotlib.pyplot as plt
from collections import Counter

# --- Setup GUI ---
root = tk.Tk()
root.geometry("600x500")
root.title("Keystroke Logging Demonstration (Safe)")

key_list = []
key_strokes = ""

# --- Session-based filenames ---
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
txt_filename = f"logs_{timestamp}.txt"
json_filename = f"logs_{timestamp}.json"

# --- File update functions ---
def update_txt_file(content):
    with open(txt_filename, "a") as txt_file:
        txt_file.write(content + "\n")

def update_json_file(key_list):
    with open(json_filename, "w") as json_file:
        json.dump(key_list, json_file, indent=4)

# --- Logging input ---
def log_input(event=None):
    global key_list, key_strokes
    user_input = entry.get()
    entry.delete(0, tk.END)

    for char in user_input:
        key_list.append({"Pressed": char})
        key_list.append({"Released": char})
        key_strokes += char
        update_txt_file(f"Pressed: {char}")
        update_txt_file(f"Released: {char}")
        update_json_file(key_list)
        log_display.insert(tk.END, f"Pressed: {char}\nReleased: {char}\n")

    log_display.insert(tk.END, f"[!] Logged input: {user_input}\n")

# --- View Logs ---
def view_logs():
    log_display.insert(tk.END, f"\n--- Contents of {txt_filename} ---\n")
    if os.path.exists(txt_filename):
        with open(txt_filename, "r") as f:
            for line in f:
                log_display.insert(tk.END, line)
    else:
        log_display.insert(tk.END, "No logs found.\n")

# --- Show Frequency Chart ---
def show_chart():
    if not key_strokes:
        log_display.insert(tk.END, "\n[!] No data to visualize yet.\n")
        return
    freq = Counter(key_strokes)
    plt.bar(freq.keys(), freq.values(), color="skyblue")
    plt.title("Frequency of Typed Characters")
    plt.xlabel("Characters")
    plt.ylabel("Count")
    plt.show()

# --- GUI Layout ---
tk.Label(root, text="Type something below:", font="Verdana 12 bold").pack(pady=10)
entry = tk.Entry(root, width=40, font=("Consolas", 12))
entry.pack(pady=10)
entry.bind("<Return>", log_input)

tk.Button(root, text="Log Input", command=log_input, font=("Verdana", 12), bg="blue", fg="white").pack(pady=5)
tk.Button(root, text="View Logs", command=view_logs, font=("Verdana", 12), bg="green", fg="white").pack(pady=5)
tk.Button(root, text="Show Chart", command=show_chart, font=("Verdana", 12), bg="purple", fg="white").pack(pady=5)

log_display = tk.Text(root, height=15, width=70, bg="black", fg="lime", font=("Consolas", 10))
log_display.pack(pady=10)

root.mainloop()
