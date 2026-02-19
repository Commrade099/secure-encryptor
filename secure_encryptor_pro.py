import tkinter as tk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
import base64
import hashlib

# =========================
# KEY GENERATION
# =========================

def generate_key(password):
    key = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(key)

# =========================
# ENCRYPT FUNCTION
# =========================

def encrypt_file():
    password = entry.get()

    if password == "":
        messagebox.showerror("Error", "Enter password")
        return

    file = filedialog.askopenfilename()

    if file == "":
        return

    key = generate_key(password)
    fernet = Fernet(key)

    with open(file, "rb") as f:
        data = f.read()

    encrypted = fernet.encrypt(data)

    with open(file + ".enc", "wb") as f:
        f.write(encrypted)

    messagebox.showinfo("Success", "File Encrypted Successfully")

# =========================
# DECRYPT FUNCTION
# =========================

def decrypt_file():
    password = entry.get()

    if password == "":
        messagebox.showerror("Error", "Enter password")
        return

    file = filedialog.askopenfilename()

    if file == "":
        return

    key = generate_key(password)
    fernet = Fernet(key)

    try:
        with open(file, "rb") as f:
            data = f.read()

        decrypted = fernet.decrypt(data)

        new_file = file.replace(".enc", "")

        with open(new_file, "wb") as f:
            f.write(decrypted)

        messagebox.showinfo("Success", "File Decrypted Successfully")

    except:
        messagebox.showerror("Error", "Wrong Password or File")

# =========================
# SHOW HIDE PASSWORD
# =========================

def toggle():
    if entry.cget('show') == "*":
        entry.config(show="")
    else:
        entry.config(show="*")

# =========================
# GUI DESIGN
# =========================

root = tk.Tk()
root.title("SECURE FILE ENCRYPTOR")
root.geometry("500x400")
root.configure(bg="#0d1117")

title = tk.Label(
    root,
    text="SECURE FILE ENCRYPTOR",
    font=("Consolas", 20, "bold"),
    fg="#00ff9f",
    bg="#0d1117"
)
title.pack(pady=20)

label = tk.Label(
    root,
    text="ENTER PASSWORD",
    font=("Consolas", 12),
    fg="#00ff9f",
    bg="#0d1117"
)
label.pack()

entry = tk.Entry(
    root,
    font=("Consolas", 14),
    width=25,
    show="*",
    bg="#161b22",
    fg="#00ff9f",
    insertbackground="#00ff9f",
    bd=0
)
entry.pack(pady=10)

show_btn = tk.Button(
    root,
    text="SHOW / HIDE",
    command=toggle,
    font=("Consolas", 10),
    bg="#21262d",
    fg="#00ff9f",
    activebackground="#30363d"
)
show_btn.pack(pady=5)

encrypt_btn = tk.Button(
    root,
    text="ENCRYPT FILE",
    command=encrypt_file,
    font=("Consolas", 12, "bold"),
    bg="#238636",
    fg="white",
    width=20
)
encrypt_btn.pack(pady=15)

decrypt_btn = tk.Button(
    root,
    text="DECRYPT FILE",
    command=decrypt_file,
    font=("Consolas", 12, "bold"),
    bg="#da3633",
    fg="white",
    width=20
)
decrypt_btn.pack(pady=5)

footer = tk.Label(
    root,
    text=">>> Developed by Sriediep",
    font=("Consolas", 9),
    fg="#00ff9f",
    bg="#0d1117"
)
footer.pack(side="bottom", pady=10)

root.mainloop()
