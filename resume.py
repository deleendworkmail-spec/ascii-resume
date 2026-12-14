import pyfiglet
import math
import time

cler = "\033[2J\033[H"

slides = [
    ("DeleEND", ["Python-разработчик (начинающий)", "DS : abobibus"]),
    ("ABOUT", ["Быстро учусь, опыта мало", "Ищу проекты для того чтобы набраться опыта"]),
    ("SKILLS", ["Python", "pygame", "ASCII анимки", "английский: B1"]),
    ("PROJECTS", ["Делал простые кликеры на Godot", "Сейчас делаю пакмана на ASCII с чистым питоном", "New : Сделал тетрис чисто на символах"]),
]

ASCII_CHARS = " .'`^\",:;Il!i><~+_-?"

WIDTH = 80
HEIGHT = 24
TOP = HEIGHT // 2
BOCK = WIDTH // 2
PAD = 2
TIMER = 60
HELLO_PAUSE = 3

def render_frame(t, title, lines):
    grid = []
    for y in range(HEIGHT):
        row = []
        for x in range(WIDTH):
            nx = x * 0.12
            ny = y * 0.24
            v = (
                math.sin(nx + t * 0.3)
                + math.sin(ny + t * 0.4)
                + math.sin((nx + ny) * 0.7 + t * 0.5)
            )
            norm = (v + 3.0) / 6.0
            row.append(ASCII_CHARS[int(norm * (len(ASCII_CHARS) - 1))])
        grid.append(row)

    art = pyfiglet.figlet_format(title, font="slant").splitlines()

    art_w = max(len(line) for line in art)
    block_h = len(art) + 2 + len(lines)
    top = TOP - block_h // 2
    art_left = BOCK - art_w // 2

    text_w = max(len("  * " + line + "  ") for line in lines)
    box_w = max(art_w, text_w)
    box_left = BOCK - box_w // 2

    for y in range(top - PAD, top + block_h + PAD):
        for x in range(box_left - PAD, box_left + box_w + PAD):
            grid[y][x] = " "

    for y, line in enumerate(art):
        for x, ch in enumerate(line):
            if ch != " ":
                grid[top + y][art_left + x] = ch

    for i, line in enumerate(lines):
        text = "  * " + line + "  "
        text_left = BOCK - len(text) // 2
        for x, ch in enumerate(text):
            grid[top + len(art) + 2 + i][text_left + x] = ch

    result = []
    for row in grid:
        result.append("".join(row))
    return "\n".join(result)


print(cler, end="")

try:
    while True:
        for title, lines in slides:
            t = 0.0
            for i in range(TIMER):
                print("\033[H" + render_frame(t, title, lines), end="", flush=True)
                t += 0.1
                time.sleep(0.05)

        print(cler, end="")
        print(pyfiglet.figlet_format("Hello World ; )", font="slant"))
        time.sleep(HELLO_PAUSE)
        print(cler, end="")
except KeyboardInterrupt:
    print(cler, end="")
