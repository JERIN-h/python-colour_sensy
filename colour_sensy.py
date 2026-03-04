import tkinter as tk
import random
import time


colors = ['Red', 'Blue', 'Green', 'Pink', 'Black',
          'Yellow', 'Orange', 'White', 'Purple', 'Brown']

score = 0
time_left = 30



def start_game(event):
    global time_left
    if time_left == 30:
        countdown()
    next_color()



def countdown():
    global time_left

    if time_left > 0:
        time_left -= 1
        time_label.config(text="Time left: " + str(time_left))
        time_label.after(1000, countdown)



def next_color():
    global score
    global time_left

    if time_left > 0:

        
        if entry.get().lower() == label.cget("fg").lower():
            score += 1

        entry.delete(0, tk.END)

        random.shuffle(colors)

        label.config(fg=colors[1], text=colors[0])

        score_label.config(text="Score: " + str(score))



root = tk.Tk()
root.title("Color Sensy Game")
root.geometry("400x300")
root.configure(bg="lightgrey")

instructions = tk.Label(root,
                         text="Type the COLOR of the word shown below",
                         font=('Helvetica', 12), bg="lightgrey")
instructions.pack(pady=10)

score_label = tk.Label(root, text="Press Enter to start",
                       font=('Helvetica', 12), bg="lightgrey")
score_label.pack()

time_label = tk.Label(root, text="Time left: " + str(time_left),
                      font=('Helvetica', 12), bg="lightgrey")
time_label.pack()

label = tk.Label(root, font=('Helvetica', 40), bg="lightgrey")
label.pack(pady=20)

entry = tk.Entry(root)
root.bind('<Return>', start_game)
entry.pack()

root.mainloop()
