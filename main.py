import tkinter as tk
from tkinter import messagebox

from analyzer import check_password
from wordlist import generate_wordlist

# -------------------------------
# Show / Hide Password
# -------------------------------
def toggle_password():
    if show_password_var.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")


# -------------------------------
# Clear All
# -------------------------------
def clear():
    password_entry.delete(0, tk.END)

    try:
        name_entry.delete(0, tk.END)
        pet_entry.delete(0, tk.END)
        year_entry.delete(0, tk.END)
        number_entry.delete(0, tk.END)
        wordlist_label.config(text="")
    except:
        pass

    result_label.config(text="")
    show_password_var.set(False)
    password_entry.config(show="*")


# -------------------------------
# Analyze Password
# -------------------------------
def analyze():
    password = password_entry.get()

    if password == "":
        result_label.config (
            text="Please enter a password!",
            fg="red"
        )
        return

    result = check_password(password)

    score = result["score"]
    crack_time = result["crack_times_display"]["online_no_throttling_10_per_second"]

    if score == 0:
        strength = "Very Weak"
        color = "red"
    elif score == 1:
        strength = "Weak"
        color = "orange"
    elif score == 2:
        strength = "Fair"
        color = "yellow"
    elif score == 3:
        strength = "Strong"
        color = "green"
    else:
        strength = "Very Strong"
        color = "dark green"

    suggestions = result["feedback"]["suggestions"]

    if len(suggestions) == 0:
        suggestion_text = "Excellent Password!"
    else:
        suggestion_text = "\n".join(suggestions)

    result_label.config(
        text=f"""
Password Strength : {strength}

Score : {score}/4

Estimated Crack Time :
{crack_time}

Suggestions :
✓ {suggestion_text}
""",
        fg=color
    )


# -------------------------------
# Generate Wordlist
# -------------------------------
def generate():
    name = name_entry.get()
    pet = pet_entry.get()
    year = year_entry.get()
    number = number_entry.get()

    if name == "":
        messagebox.showwarning(
            "Warning",
            "Please enter your name."
        )
        return

    generate_wordlist(name, pet, year, number)

    wordlist_label.config(
        text="✅ Wordlist generated successfully!\nSaved as generated_wordlist.txt",
        fg="green"
    )


# -------------------------------
# Copy Password
# -------------------------------
def copy_password():
    password = password_entry.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "No password to copy!"
        )
        return

    window.clipboard_clear()
    window.clipboard_append(password)

    messagebox.showinfo(
        "Copied",
        "Password copied to clipboard!"
    )


# -------------------------------
# Main Window
# -------------------------------
window = tk.Tk()
window.configure(bg="#121212")
window.title("CYBERSECURITY PASSWORD ANALYZER")
window.geometry("650x850")
fg="lime"


# -------------------------------
# Title
# -------------------------------
title = tk.Label(
    window,
    text="🛡️ CYBERSECURITY PASSWORD ANALYZER 🔐",
    font=("Bahnschrift", 20, "bold"),
    bg="#1E1E2F",
    fg="#00FF99"
)
title.pack(pady=20)


password_label = tk.Label(
    window,
    text="Enter Password",
    font=("Arial", 12)
)
password_label.pack()

password_entry = tk.Entry(
    window,
    width=35,
    show="*",
    font=("Arial", 12),
    bg="#3C3F58",
    fg="white",
    insertbackground="white"
)
password_entry.pack(pady=10)

show_password_var = tk.BooleanVar()

show_password_checkbox = tk.Checkbutton(
    window,
    text="Show Password",
    variable=show_password_var,
    command=toggle_password,
    font=("Arial", 11)
)
show_password_checkbox.pack()


# -------------------------------
# Buttons
# -------------------------------
button_frame = tk.Frame(window,bg="#1E1E2F")
button_frame.pack(pady=20)

analyze_button = tk.Button(
    button_frame,
    text="Analyze",
    command=analyze,
    width=12,
    bg="green",
    fg="white",
    font=("Arial", 11)
)
analyze_button.grid(row=0, column=0, padx=5)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    command=clear,
    width=12,
    bg="red",
    fg="white",
    font=("Arial", 11)
)
clear_button.grid(row=0, column=1, padx=5)

copy_button = tk.Button(
    button_frame,
    text="Copy Password",
    command=copy_password,
    width=15,
    bg="blue",
    fg="white",
    font=("Arial", 11)
)
copy_button.grid(row=0, column=2, padx=5)


# -------------------------------
# Result
# -------------------------------
result_label = tk.Label(
    window,
    text="",
    font=("Arial", 12),
    justify="left",
    bg="#2B2B3C",
    fg="white",
    relief="groove",
    bd=2,
    width=40,
    height=12

)
result_label.pack(pady=20)


# -------------------------------
# Wordlist Generator
# -------------------------------
heading = tk.Label(
    window,
    text="Custom Wordlist Generator",
    font=("Arial", 16, "bold")
)
heading.pack(pady=10)

tk.Label(window, text="Name").pack()
name_entry = tk.Entry(window, width=35,bg="#3C3F58",
    fg="white",
    insertbackground="white")
name_entry.pack()

tk.Label(window, text="Pet Name").pack()
pet_entry = tk.Entry(window, width=35,bg="#3C3F58",
    fg="white",
    insertbackground="white")
pet_entry.pack()

tk.Label(window, text="Birth Year").pack()
year_entry = tk.Entry(window, width=35,bg="#3C3F58",
    fg="white",
    insertbackground="white")
year_entry.pack()

tk.Label(window, text="Favourite Number").pack()
number_entry = tk.Entry(window, width=35,bg="#3C3F58",
    fg="white",
    insertbackground="white")
number_entry.pack()

generate_button = tk.Button(
    window,
    text="Generate Wordlist",
    command=generate,
    bg="blue",
    fg="white"
)
generate_button.pack(pady=15)

wordlist_label = tk.Label(window, text="")
wordlist_label.pack()


# -------------------------------
# Run
# -------------------------------
window.mainloop()