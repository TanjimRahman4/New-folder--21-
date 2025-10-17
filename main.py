import tkinter as tk
import random
from tkinter import messagebox

# Game logic
def play(user_choice):
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)
    result = ""

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    lbl_result.config(text=f"You chose {user_choice}\nComputer chose {computer_choice}\n\n{result}")

# Create window
window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("400x400")
window.configure(bg="#2E2E2E")

# Title Label
lbl_title = tk.Label(window, text="Rock Paper Scissors", font=("Arial", 18, "bold"), fg="white", bg="#2E2E2E")
lbl_title.pack(pady=20)

# Buttons for user choice
frame = tk.Frame(window, bg="#2E2E2E")
frame.pack(pady=20)

btn_rock = tk.Button(frame, text="🕳 Rock", font=("Arial", 14, "bold"), bg="#FF6B6B", fg="white", width=10,
                     command=lambda: play("Rock"))
btn_rock.grid(row=0, column=0, padx=10)

btn_paper = tk.Button(frame, text="📄 Paper", font=("Arial", 14, "bold"), bg="#4ECDC4", fg="white", width=10,
                      command=lambda: play("Paper"))
btn_paper.grid(row=0, column=1, padx=10)

btn_scissors = tk.Button(frame, text="✂️ Scissors", font=("Arial", 14, "bold"), bg="#1A535C", fg="white", width=10,
                         command=lambda: play("Scissors"))
btn_scissors.grid(row=0, column=2, padx=10)

# Result Label
lbl_result = tk.Label(window, text="", font=("Arial", 14), fg="white", bg="#2E2E2E", justify="center")
lbl_result.pack(pady=30)

# Reset Button
def reset():
    lbl_result.config(text="")

btn_reset = tk.Button(window, text="🔁 Play Again", font=("Arial", 12, "bold"), bg="#FFB400", fg="black", command=reset)
btn_reset.pack(pady=10)

# Exit Button
btn_exit = tk.Button(window, text="❌ Exit", font=("Arial", 12, "bold"), bg="#FF3B3B", fg="white", command=window.quit)
btn_exit.pack(pady=5)

window.mainloop()
