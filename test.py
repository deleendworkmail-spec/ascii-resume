import math
import time

ASCII_CHARS = (
    " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
)

WIDTH = 160
HEIGHT = 48


def render_frame(t):
  lines = []
  scale = len(ASCII_CHARS) - 1  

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
      # Нашёл тему что если делить на 8 а не 6 то круги заполняются и переливаются. 
      norm = (v + 3.0) / 8.0
      char_idx = int(norm * scale)
      row.append(ASCII_CHARS[char_idx])
    lines.append("".join(row))

  return "\n".join(lines)


def main():
  print("\033[?25l", end="")  # Прячем курсор
  t = 0.0
  try:
    while True:
      frame = render_frame(t)
      print(f"\033[H{frame}", end="", flush=True)
      t += 0.1
      time.sleep(0.03)
  except KeyboardInterrupt:
    pass  # ловим Ctrl + C без ошибки
  finally:
    print("\033[?25h")  # возвращаем курсор при выходе


if __name__ == "__main__":
  main()
