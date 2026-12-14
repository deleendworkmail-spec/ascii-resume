

import random
import time
import sys
import select
import termios
import tty

def get_key():
    if select.select([sys.stdin], [], [], 0)[0]:
        return sys.stdin.read(1)
    return None

widht = 10
height = 20
field = []

score_full = 0
lines_now = 0
score = 0
score_list = []
game_over = False

interval = 0.05
cd = 0
clear_row = 0

speed = 3
speeds = [14, 11, 9, 6, 4]

language = "eng"

languages = [
    "eng", "rus", "ukr", "ger", "fra",
    "spa", "ita", "pol", "jpn", "chi"
]

language_names = {
    "eng": "English",
    "rus": "Русский",
    "ukr": "Українська",
    "ger": "Deutsch",
    "fra": "Français",
    "spa": "Español",
    "ita": "Italiano",
    "pol": "Polski",
    "jpn": "日本語",
    "chi": "中文"
}

translations = {
    "Start": [
        "Start", "Начать", "Почати", "Starten", "Commencer",
        "Iniciar", "Inizia", "Start", "スタート", "开始"
    ],
    "Settings": [
        "Settings", "Настройки", "Налаштування", "Einstellungen",
        "Paramètres", "Configuración", "Impostazioni",
        "Ustawienia", "設定", "设置"
    ],
    "Exit": [
        "Exit", "Выход", "Вихід", "Beenden", "Quitter",
        "Salir", "Esci", "Wyjście", "終了", "退出"
    ],
    "Speed": [
        "Speed", "Скорость", "Швидкість", "Geschwindigkeit",
        "Vitesse", "Velocidad", "Velocità", "Prędkość",
        "速度", "速度"
    ],
    "Language": [
        "Language", "Язык", "Мова", "Sprache", "Langue",
        "Idioma", "Lingua", "Język", "言語", "语言"
    ],
    "Back": [
        "Enter - back", "Enter - назад", "Enter - назад",
        "Enter - zurück", "Entrée - retour", "Enter - volver",
        "Invio - indietro", "Enter - powrót",
        "Enter - 戻る", "Enter - 返回"
    ],
    "Change": [
        "a / d - change", "a / d - изменить",
        "a / d - змінити", "a / d - ändern",
        "a / d - changer", "a / d - cambiar",
        "a / d - cambia", "a / d - zmień",
        "a / d - 変更", "a / d - 切换"
    ],
    "Score": [
        "Score", "Очки", "Очки", "Punkte", "Score",
        "Puntuación", "Punteggio", "Wynik", "スコア", "分数"
    ],
    "Lines": [
        "Lines", "Линии", "Лінії", "Linien", "Lignes",
        "Líneas", "Linee", "Linie", "ライン", "消したライン"
    ],
    "Next": [
        "Next", "Следующая", "Наступна", "Nächste",
        "Suivante", "Siguiente", "Prossimo", "Następna",
        "次", "下一个"
    ],
    "Game Over": [
        "GAME OVER", "ИГРА ОКОНЧЕНА", "ГРУ ЗАВЕРШЕНО",
        "SPIEL VORBEI", "FIN DU JEU", "FIN DEL JUEGO",
        "FINE DEL GIOCO", "KONIEC GRY",
        "ゲームオーバー", "游戏结束"
    ],
    "Translated": [
        "Translated with AI",
        "Переведено при помощи ИИ",
        "Перекладено за допомогою ШІ",
        "Mit KI übersetzt",
        "Traduit avec l'IA",
        "Traducido con IA",
        "Tradotto con IA",
        "Przetłumaczono przy pomocy AI",
        "AIによって翻訳されました",
        "由人工智能翻译"
    ],
    "Controls": [
        "Controls", "Управление", "Керування", "Steuerung",
        "Commandes", "Controles", "Comandi", "Sterowanie",
        "操作方法", "操作说明"
    ],
    "Left": [
        "Left", "Влево", "Ліворуч", "Links",
        "Gauche", "Izquierda", "Sinistra", "Lewo",
        "左", "左"
    ],
    "Right": [
        "Right", "Вправо", "Праворуч", "Rechts",
        "Droite", "Derecha", "Destra", "Prawo",
        "右", "右"
    ],
    "Down": [
        "Down", "Вниз", "Вниз", "Runter",
        "Bas", "Abajo", "Giù", "Dół",
        "下", "下"
    ],
    "Rotate": [
        "Rotate", "Поворот", "Поворот", "Drehen",
        "Rotation", "Girar", "Ruota", "Obrót",
        "回転", "旋转"
    ],
    "Rotate left": [
        "Rotate left", "Поворот влево", "Поворот ліворуч",
        "Links drehen", "Tourner à gauche", "Girar a la izquierda",
        "Ruota a sinistra", "Obrót w lewo", "左回転", "向左旋转"
    ],
    "Quit": [
        "Quit", "Выход", "Вихід", "Beenden",
        "Quitter", "Salir", "Esci", "Wyjście",
        "終了", "退出"
    ]
}

def translate(text):
    if text not in translations:
        return text
    return translations[text][languages.index(language)]


start_pos_x = 4

i_form = [
    [0,0,0,0],
    [1,1,1,1],
    [0,0,0,0],
    [0,0,0,0]
]
cube_form = [
    [1,1],
    [1,1]
]
t_form = [
    [0,1,0],
    [1,1,1],
    [0,0,0]
]
s_form = [
    [0,1,1],
    [1,1,0],
    [0,0,0]
]
z_form = [
    [1,1,0],
    [0,1,1],
    [0,0,0]
]
j_form = [
    [1,0,0],
    [1,1,1],
    [0,0,0]
]
l_form = [
    [0,0,1],
    [1,1,1],
    [0,0,0]
]
g_form = [
    [1,1,1],
    [1,0,0],
    [1,0,0]
]
big_cube_form = [
    [1,1,1],
    [1,1,1],
    [1,1,1]
]


def settings():
    global speed, language

    selected = 0
    redraw = True

    while True:
        if redraw == True:
            print("\033[2J\033[H")
            print(translate("Settings"))
            print("")

            if selected == 0:
                print("> " + translate("Speed") + ": < " + str(speed) + " >")
            else:
                print("  " + translate("Speed") + ": < " + str(speed) + " >")

            print("")

            if selected == 1:
                print("> " + translate("Language") + ":")
            else:
                print("  " + translate("Language") + ":")

            for lang in languages:
                if lang == language:
                    print("> " + language_names[lang])
                else:
                    print("  " + language_names[lang])

            print("")
            print(translate("Change") + ", " + translate("Back"))
            print("")
            print("*" + translate("Translated") + "*")

            redraw = False

        key = get_key()

        if key == "\n" or key == "\r":
            return

        elif (key == "a" or key == "ф") and selected == 0 and speed > 1:
            speed -= 1
            redraw = True

        elif (key == "d" or key == "в") and selected == 0 and speed < 5:
            speed += 1
            redraw = True

        elif (key == "a" or key == "ф") and selected == 1:
            idx = languages.index(language)
            language = languages[(idx - 1) % len(languages)]
            redraw = True

        elif (key == "d" or key == "в") and selected == 1:
            idx = languages.index(language)
            language = languages[(idx + 1) % len(languages)]
            redraw = True

        elif (key == "s" or key == "ы") and selected < 1:
            selected += 1
            redraw = True

        elif (key == "w" or key == "ц") and selected > 0:
            selected -= 1
            redraw = True

        time.sleep(0.05)


def menu():
    items = ["Start", "Settings", "Exit"]
    selected = 0
    redraw = True

    while True:
        if redraw == True:
            print("\033[2J\033[H")

            for i in range(len(items)):
                if i == selected:
                    print("> " + translate(items[i]))
                else:
                    print("  " + translate(items[i]))

            redraw = False

        key = get_key()

        if key == "\n" or key == "\r":
            if selected == 1:
                settings()
                redraw = True
            else:
                return selected

        elif (key == "s" or key == "ы") and selected < 2:
            selected += 1
            redraw = True

        elif (key == "w" or key == "ц") and selected > 0:
            selected -= 1
            redraw = True

        time.sleep(0.05)


form_names = [i_form, cube_form, t_form, s_form, z_form, j_form, l_form]
next_form = random.choice(form_names)


def frm():
    global next_form
    form = next_form
    next_form = random.choice(form_names)
    return form


def top_y(f):
    for r in range(len(f)):
        for c in range(len(f)):
            if f[r][c] != 0:
                return 1 - r
    return 1


def next_frm():
    col = widht + 3

    print(f"\033[1;{col}H{translate('Score')}: {score}      ", end="")
    print(f"\033[2;{col}H{translate('Lines')}: {score_full}      ", end="")
    print(f"\033[4;{col}H{translate('Next')}:", end="")

    for y in range(4):
        row_form = ""

        for x in range(4):
            if y < len(next_form) and x < len(next_form[y]) and next_form[y][x] == 1:
                row_form += "N"
            else:
                row_form += " "

        print(f"\033[{5 + y};{col}H{row_form}", end="")

    print(f"\033[10;{col}H{translate('Controls')}:          ", end="")
    print(f"\033[12;{col}HA - {translate('Left')}          ", end="")
    print(f"\033[13;{col}HD - {translate('Right')}          ", end="")
    print(f"\033[14;{col}HS - {translate('Down')}          ", end="")
    print(f"\033[15;{col}HE - {translate('Rotate')}          ", end="")
    print(f"\033[16;{col}HQ - {translate('Rotate left')}          ", end="")
    print(f"\033[17;{col}HX - {translate('Quit')}          ", end="")


for scor in range(1, height + 1):
    score_list.append([scor, scor * 100])

form = frm()
px = start_pos_x
py = top_y(form)

for field_y in range(height):
    field.append([0] * widht)


def render():
    print("\033[H", end="")
    n = len(form)

    for y in range(height):
        row = ""

        for x in range(widht):
            r = y - py
            c = x - px

            if y == 0 or y == height - 1 or x == 0 or x == widht - 1:
                row += "#"

            elif 0 <= r < n and 0 <= c < n and form[r][c] != 0:
                row += "N"

            elif field[y][x] != 0:
                row += "M"

            else:
                row += " "

        print(row)


def fits(f, fy, fx):
    n = len(f)

    for r in range(n):
        for c in range(n):
            if f[r][c] != 0:
                ny = fy + r
                nx = fx + c

                if nx <= 0 or nx >= widht - 1 or ny >= height - 1 or ny <= 0:
                    return False

                elif field[ny][nx] != 0:
                    return False

    return True


def bord(dy, dx):
    return fits(form, py + dy, px + dx)


def rotate(f, d):
    n = len(f)
    new = []

    for r in range(n):
        row = []

        for c in range(n):
            if d == 1:
                row.append(f[n - 1 - c][r])
            else:
                row.append(f[c][n - 1 - r])

        new.append(row)

    return new


def turn(d):
    global form, px

    new = rotate(form, d)

    for kick in (0, -1, 1, -2, 2):
        if fits(new, py, px + kick):
            form = new
            px += kick
            return


def find_full():
    global score_full, lines_now

    for xy in range(height - 2, 0, -1):
        full = 1

        for xx in range(1, widht - 1):
            if field[xy][xx] == 0:
                full = 0

        if full == 1:
            score_full += 1
            lines_now += 1
            return xy

    return 0


def step():
    global clear_row, score, lines_now

    field[clear_row] = field[clear_row - 1].copy()
    clear_row -= 1

    if clear_row == 0:
        clear_row = find_full()

        if clear_row == 0 and lines_now > 0:
            idx = min(lines_now, len(score_list)) - 1
            score += score_list[idx][1] * lines_now
            lines_now = 0


def fall():
    global form, px, py, clear_row, lines_now

    if bord(1, 0) == True:
        py += 1

    else:
        n = len(form)

        for r in range(n):
            for c in range(n):
                if form[r][c] != 0:
                    field[py + r][px + c] = 1

        lines_now = 0
        clear_row = find_full()
        px = start_pos_x
        form = frm()
        py = top_y(form)


print("\033[2J")

old = termios.tcgetattr(sys.stdin)
tty.setcbreak(sys.stdin.fileno())

try:
    if menu() == 2:
        sys.exit()

    print("\033[2J")

    while True:
        render()
        key = get_key()
        next_frm()

        if key == "x" or key == "ч":
            break

        elif clear_row > 0:
            step()

        else:
            if fits(form, py, px) == False:
                game_over = True
                break

            if key == "a" or key == "ф":
                if bord(0, -1) == True:
                    px -= 1

            elif key == "d" or key == "в":
                if bord(0, 1) == True:
                    px += 1

            elif key == "s" or key == "ы":
                fall()
                cd = 0

            elif key == "e" or key == "у":
                turn(1)

            elif key == "q" or key == "й":
                turn(-1)

            if cd >= speeds[speed - 1]:
                fall()
                cd = 0

            else:
                cd += 1

        time.sleep(interval)

finally:
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old)


print(f"\033[{height + 2};1H", end="")

if game_over:
    print(translate("Game Over"))

print(translate("Score") + ":", score, " ", translate("Lines") + ":", score_full)
print()
