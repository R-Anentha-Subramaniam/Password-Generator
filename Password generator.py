import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import string
import secrets
import random

# Password generator GUI
# Save as "Password generator.py"

# --- helpers ---
def secure_shuffle(lst):
    sysrand = random.SystemRandom()
    sysrand.shuffle(lst)
    return lst

def generate():
    mode = mode_var.get()
    try:
        length = int(length_var.get())
    except ValueError:
        messagebox.showerror("Error", "Invalid length")
        return

    if mode == "PIN":
        if length <= 0:
            messagebox.showerror("Error", "Length must be positive")
            return
        chars = string.digits
        result = ''.join(secrets.choice(chars) for _ in range(length))
    else:  # Password
        pools = []
        if lower_var.get(): pools.append(string.ascii_lowercase)
        if upper_var.get(): pools.append(string.ascii_uppercase)
        if digits_var.get(): pools.append(string.digits)
        if symbols_var.get(): pools.append("!@#$%^&*()-_=+[]{};:,.<>?/\\|`~")

        if not pools:
            messagebox.showerror("Error", "Select at least one character set")
            return

        if length < len(pools):
            messagebox.showwarning("Warning", f"Length increased to {len(pools)} to include all selected sets")
            length = len(pools)

        # ensure at least one char from each selected pool
        result_chars = [secrets.choice(pool) for pool in pools]
        combined = "".join(pools)
        for _ in range(length - len(result_chars)):
            result_chars.append(secrets.choice(combined))
        secure_shuffle(result_chars)
        result = "".join(result_chars)

    output_var.set(result)
    # auto-select and copy to clipboard
    result_entry.select_range(0, tk.END)
    root.clipboard_clear()
    root.clipboard_append(result)

def save_to_file():
    val = output_var.get()
    if not val:
        messagebox.showinfo("Info", "Nothing to save")
        return
    path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        title="Save generated value"
    )
    if path:
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(val)
            messagebox.showinfo("Saved", f"Saved to {path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file:\n{e}")

# --- UI ---
root = tk.Tk()
root.title("Password / PIN Generator")
root.resizable(False, False)
pad = {"padx": 10, "pady": 8}

main = ttk.Frame(root)
main.grid(sticky="nsew", **pad)

ttk.Label(main, text="Mode:", style="Header.TLabel").grid(row=0, column=0, sticky="w")
ttk.Label(main, text="Length:", style="Header.TLabel").grid(row=2, column=0, sticky="w")


mode_var = tk.StringVar(value="Password")
ttk.Label(main, text="Mode:").grid(row=0, column=0, sticky="w")
mframe = ttk.Frame(main)
mframe.grid(row=0, column=1, sticky="w")
ttk.Radiobutton(mframe, text="Password", variable=mode_var, value="Password").grid(row=0, column=0)
ttk.Radiobutton(mframe, text="PIN", variable=mode_var, value="PIN").grid(row=0, column=1)

# Password options
lower_var = tk.BooleanVar(value=True)
upper_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=False)

opts = ttk.Frame(main)
opts.grid(row=1, column=0, columnspan=2, sticky="w")
ttk.Checkbutton(opts, text="lower", variable=lower_var).grid(row=0, column=0)
ttk.Checkbutton(opts, text="UPPER", variable=upper_var).grid(row=0, column=1)
ttk.Checkbutton(opts, text="digits", variable=digits_var).grid(row=0, column=2)
ttk.Checkbutton(opts, text="symbols", variable=symbols_var).grid(row=0, column=3)

# Length
ttk.Label(main, text="Length:").grid(row=2, column=0, sticky="w")
length_var = tk.IntVar(value=12)
length_spin = ttk.Spinbox(main, from_=1, to=128, textvariable=length_var, width=6)
length_spin.grid(row=2, column=1, sticky="w")

# Generate and output
btn = ttk.Button(main, text="Generate", command=generate)
btn.grid(row=3, column=0, sticky="w", **pad)

output_var = tk.StringVar()
result_entry = ttk.Entry(main, textvariable=output_var, width=40)
result_entry.grid(row=3, column=1, sticky="w", **pad)

def copy_clipboard():
    val = output_var.get()
    if val:
        root.clipboard_clear()
        root.clipboard_append(val)

copy_btn = ttk.Button(main, text="Copy", command=copy_clipboard)
copy_btn.grid(row=4, column=1, sticky="e", **pad)

save_btn = ttk.Button(main, text="Save...", command=save_to_file)
save_btn.grid(row=4, column=0, sticky="w", **pad)

# Tip label
ttk.Label(main, text="Generated value is copied to clipboard automatically.").grid(row=5, column=0, columnspan=2, sticky="w", **pad)

root.mainloop()