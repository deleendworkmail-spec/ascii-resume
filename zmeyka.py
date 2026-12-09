
import tkinter as tk
import random

root = tk.Tk()
root.geometry("600x600")
root.title("Snake")
root.resizable(False, False)

canvas = tk.Canvas(root, width=600, height=600, bg="black")
canvas.pack()

CELL = 20
WIDTH = 600
HEIGHT = 600

snake = [[100, 100], [80, 100], [60, 100]]
direction = "Right"
next_direction = "Right"
score = 0
game_over = False

food = [200, 200]

def draw():
    canvas.delete("all")

    for x, y in snake:
        canvas.create_rectangle(
            x, y, x + CELL, y + CELL,
            fill="green", outline="black"
        )

    canvas.create_rectangle(
        food[0], food[1],
        food[0] + CELL, food[1] + CELL,
        fill="red", outline="black"
    )

    canvas.create_text(
        50, 20, text=f"Score: {score}",
        fill="white", font=("Arial", 16)
    )

def spawn_food():
    while True:
        x = random.randrange(0, WIDTH, CELL)
        y = random.randrange(0, HEIGHT, CELL)

        if [x, y] not in snake:
            return [x, y]

def change_direction(event):
    global next_direction

    keys = {
        "Up": "Up",
        "Down": "Down",
        "Left": "Left",
        "Right": "Right"
    }

    new_direction = keys.get(event.keysym)

    if new_direction is None:
        return

    opposites = {
        "Up": "Down",
        "Down": "Up",
        "Left": "Right",
        "Right": "Left"
    }

    if new_direction != opposites[direction]:
        next_direction = new_direction

def move():
    global direction, food, score, game_over

    if game_over:
        return

    direction = next_direction

    head_x, head_y = snake[0]

    if direction == "Up":
        head_y -= CELL
    elif direction == "Down":
        head_y += CELL
    elif direction == "Left":
        head_x -= CELL
    elif direction == "Right":
        head_x += CELL

    new_head = [head_x, head_y]

    ate_food = new_head == food

    if not ate_food:
        snake.pop()

    if (
        head_x < 0 or head_x >= WIDTH
        or head_y < 0 or head_y >= HEIGHT
        or new_head in snake
    ):
        game_over = True
        canvas.create_text(
            300, 300,
            text="GAME OVER",
            fill="red",
            font=("Arial", 35, "bold")
        )
        canvas.create_text(
            300, 350,
            text="Press R to restart",
            fill="white",
            font=("Arial", 18)
        )
        return

    snake.insert(0, new_head)

    if ate_food:
        score += 1
        food = spawn_food()

    draw()
    root.after(120, move)

def restart(event=None):
    global snake, direction, next_direction
    global score, food, game_over

    if not game_over:
        return

    snake = [[100, 100], [80, 100], [60, 100]]
    direction = "Right"
    next_direction = "Right"
    score = 0
    food = spawn_food()
    game_over = False

    draw()
    move()

root.bind("<Up>", change_direction)
root.bind("<Down>", change_direction)
root.bind("<Left>", change_direction)
root.bind("<Right>", change_direction)
root.bind("<r>", restart)
root.bind("<R>", restart)

food = spawn_food()
draw()
move()

root.mainloop()

