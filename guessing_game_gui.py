import tkinter as tk
import random

# -------------------- GAME DATA --------------------
levels = {
    1: {"max": 10, "chances": 5},
    2: {"max": 50, "chances": 7},
    3: {"max": 100, "chances": 10}
}

current_level = 1
secret_number = 0
remaining_chances = 0

# -------------------- WINDOW SETUP --------------------
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("460x360")
root.configure(bg="#9b00ff")

# -------------------- UI COMPONENTS --------------------
title_label = tk.Label(
    root,
    text="Number Guessing Game",
    font=("Arial", 18, "bold"),
    bg="#9b00ff",
    fg="white"
)
title_label.pack(pady=10)

level_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    bg="#9b00ff",
    fg="white"
)
level_label.pack()

entry = tk.Entry(
    root,
    font=("Arial", 14),
    justify="center"
)
entry.pack(pady=10)
entry.focus()

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    bg="#9b00ff",
    fg="white"
)
result_label.pack(pady=10)

# -------------------- FUNCTIONS --------------------
def start_level(level):
    global secret_number, remaining_chances, current_level

    current_level = level
    secret_number = random.randint(1, levels[level]["max"])
    remaining_chances = levels[level]["chances"]

    level_label.config(
        text=f"Level {level} | Guess: 1 - {levels[level]['max']} | Chances: {remaining_chances}"
    )

    result_label.config(text="")
    entry.delete(0, tk.END)
    entry.focus()
    hide_option_buttons()

def check_guess():
    global remaining_chances

    try:
        guess = int(entry.get())
        entry.delete(0, tk.END)

        remaining_chances -= 1

        if guess < secret_number:
            result_label.config(text=f"Too Low! Chances left: {remaining_chances}")
        elif guess > secret_number:
            result_label.config(text=f"Too High! Chances left: {remaining_chances}")
        else:
            result_label.config(text="🎉 Correct! Level Completed")
            show_option_buttons()
            return

        if remaining_chances == 0:
            result_label.config(text="❌ No chances left! Game Over")
            show_option_buttons()

    except ValueError:
        result_label.config(text="⚠️ Please enter a valid number")
        entry.delete(0, tk.END)

# -------------------- GUESS BUTTON --------------------
guess_btn = tk.Button(
    root,
    text="Guess",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="#9b00ff",
    width=10,
    command=check_guess
)
guess_btn.pack()

# Enable Enter key
root.bind("<Return>", lambda event: check_guess())

# -------------------- OPTION BUTTONS --------------------
option_frame = tk.Frame(root, bg="#9b00ff")

def show_option_buttons():
    option_frame.pack(pady=10)

def hide_option_buttons():
    option_frame.pack_forget()

def next_level():
    if current_level < 3:
        start_level(current_level + 1)
    else:
        result_label.config(text="🏆 Congratulations! All Levels Completed")

def previous_level():
    if current_level > 1:
        start_level(current_level - 1)

tk.Button(
    option_frame,
    text="Continue",
    width=10,
    command=next_level
).grid(row=0, column=0, padx=5)

tk.Button(
    option_frame,
    text="Previous",
    width=10,
    command=previous_level
).grid(row=0, column=1, padx=5)

tk.Button(
    option_frame,
    text="Exit",
    width=10,
    command=root.destroy
).grid(row=0, column=2, padx=5)

# -------------------- START GAME --------------------
start_level(1)
root.mainloop()
