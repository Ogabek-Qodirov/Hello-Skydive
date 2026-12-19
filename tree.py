import tkinter as tk
from random import Random

root = tk.Tk()
root.title("Happy New Year")
canvas = tk.Canvas(root, width=720, height=720, bg="#081a32", highlightthickness=0)
canvas.pack()

# A snowy night
rng = Random(2027)
for _ in range(120): x, y, r = rng.randrange(720), rng.randrange(620), rng.choice((1, 2, 3)); canvas.create_oval(x-r, y-r, x+r, y+r, fill="#d9edff", outline="")
canvas.create_text(360, 55, text="HAPPY NEW YEAR!", fill="#ffe59a", font=("Georgia", 32, "bold"))
canvas.create_oval(-100, 620, 820, 820, fill="#e9f6ff", outline="")

# Trunk and evergreen branches
canvas.create_rectangle(330, 545, 390, 650, fill="#784727", outline="")
canvas.create_polygon(360, 220, 115, 590, 605, 590, fill="#0c6745", outline="#36a973", width=3)
canvas.create_polygon(360, 170, 165, 475, 555, 475, fill="#087a4f", outline="#42b883", width=3)
canvas.create_polygon(360, 125, 220, 350, 500, 350, fill="#09875a", outline="#53c58d", width=3)
canvas.create_polygon(360, 92, 370, 116, 397, 118, 376, 135, 382, 161, 360, 147, 338, 161, 344, 135, 323, 118, 350, 116, fill="#ffd75e", outline="#fff1aa", width=2)

# Golden garlands
canvas.create_line(250, 320, 315, 340, 410, 340, 470, 320, fill="#f7d46b", width=4, smooth=True)
canvas.create_line(205, 435, 280, 460, 440, 460, 515, 435, fill="#f7d46b", width=4, smooth=True)
canvas.create_line(155, 550, 250, 580, 470, 580, 565, 550, fill="#f7d46b", width=4, smooth=True)

# Colorful ornaments
ornaments = [(360, 195, "#f26868"), (310, 275, "#ffd75e"), (402, 270, "#75cfff"), (270, 370, "#ed5f72"), (355, 385, "#ffd75e"), (452, 375, "#9ddcff"), (220, 500, "#75cfff"), (300, 515, "#f26868"), (385, 505, "#b995ff"), (475, 510, "#ffd75e"), (360, 565, "#f26868")]
for x, y, color in ornaments: canvas.create_oval(x-10, y-10, x+10, y+10, fill=color, outline="#fff0c0"); canvas.create_oval(x-5, y-6, x-1, y-2, fill="white", outline="")
root.mainloop()
