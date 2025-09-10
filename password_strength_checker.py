import tkinter as tk
import re

def check_password_strength():
    password = entry.get()
    score = 0

    # Rule 1: Length
    if len(password) >= 8:
        score += 1

    # Rule 2: Uppercase letter
    if re.search(r"[A-Z]", password):
        score += 1

    # Rule 3: Lowercase letter
    if re.search(r"[a-z]", password):
        score += 1

    # Rule 4: Digit
    if re.search(r"[0-9]", password):
        score += 1

    # Rule 5: Special character
    if re.search(r"[@$!%*?&]", password):
        score += 1

    # Display result with colors
    if score == 5:
        result.config(text="Strong 💪", fg="green")
    elif score >= 3:
        result.config(text="Medium 🙂", fg="orange")
    else:
        result.config(text="Weak ❌", fg="red")


# ---------------- GUI ----------------
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x250")
root.config(bg="#f0f8ff")  # light blue background

# Title
tk.Label(root, text="🔒 Password Strength Checker", font=("Arial", 16, "bold"), bg="#f0f8ff", fg="#333").pack(pady=10)

# Password Entry
tk.Label(root, text="Enter Password:", font=("Arial", 12), bg="#f0f8ff").pack(pady=5)
entry = tk.Entry(root, font=("Arial", 12), show="*")
entry.pack(pady=5)

# Check Button
tk.Button(root, text="Check Strength", command=check_password_strength,
          font=("Arial", 12, "bold"), bg="#1e90ff", fg="white", padx=10, pady=5).pack(pady=10)

# Result Label
result = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#f0f8ff")
result.pack(pady=10)

root.mainloop()
