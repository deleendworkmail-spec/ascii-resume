
import tkinter as tk
import random

root = tk.Tk()
root.geometry("800x600")
root.title("Matrix")

canvas = tk.Canvas(
    root,
    width=800,
    height=600,
    bg="black",
    highlightthickness=0
)
canvas.pack()

streams = []
singles = []

# Цвета символов
colors = ["#00FF00", "#00CC00", "#008800", "#005500"]


# Создаём длинные и короткие потоки
def create_streams(amount, min_length, max_length):

    for i in range(amount):

        x = random.randint(0, 800)
        y = random.randint(-1000, 0)

        length = random.randint(min_length, max_length)

        stream = []

        for j in range(length):

            number = canvas.create_text(
                x, y - j * 20,
                text=str(random.randint(0, 9)),
                fill=random.choice(colors),
                font=("Courier", 16, "bold")
            )

            stream.append(number)

        speed = random.randint(2, 8)

        streams.append([stream, speed])


# Длинные потоки
create_streams(35, 15, 25)

# Короткие потоки
create_streams(50, 5, 9)


# Создаём одиночные цифры
for i in range(200):

    x = random.randint(0, 800)
    y = random.randint(-600, 0)

    number = canvas.create_text(
        x, y,
        text=str(random.randint(0, 9)),
        fill=random.choice(colors),
        font=("Courier", 14)
    )

    speed = random.randint(2, 10)

    singles.append([number, speed])


# Анимация
def move():

    # Двигаем потоки
    for item in streams:

        stream = item[0]
        speed = item[1]

        for number in stream:
            canvas.move(number, 0, speed)

        pos = canvas.coords(stream[-1])

        if pos[1] > 600:

            x = random.randint(0, 800)
            y = random.randint(-500, -100)

            for j, number in enumerate(stream):
                canvas.coords(number, x, y - j * 20)
                canvas.itemconfig(
                    number,
                    text=str(random.randint(0, 9)),
                    fill=random.choice(colors)
                )

    # Двигаем одиночные цифры
    for item in singles:

        number = item[0]
        speed = item[1]

        canvas.move(number, 0, speed)

        pos = canvas.coords(number)

        if pos[1] > 620:

            canvas.coords(
                number,
                random.randint(0, 800),
                random.randint(-200, 0)
            )

            canvas.itemconfig(
                number,
                text=str(random.randint(0, 9)),
                fill=random.choice(colors)
            )

    root.after(30, move)


move()
root.mainloop()
