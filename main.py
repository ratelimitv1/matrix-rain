"""
Matrix Rain - Terminal animation with falling green characters.
"""

import os
import sys
import time
import random
import shutil

from colorama import Fore, Style, init
init()

# ─────────────────────────────────────────────────────────────────────────────
#  CONFIG
# ─────────────────────────────────────────────────────────────────────────────
CHARS = "abcdefghijklmnopqrstuvwxyz0123456789@#$%&*!?><{}[]|/\\~^"
KATAKANA = "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン"
SPEED = 0.04
DROP_CHANCE = 0.03
FADE_STEPS = 4

# ─────────────────────────────────────────────────────────────────────────────
#  RAIN
# ─────────────────────────────────────────────────────────────────────────────
def get_char():
    if random.random() < 0.3:
        return random.choice(KATAKANA)
    return random.choice(CHARS)

def main():
    if os.name == "nt":
        os.system("")

    os.system('cls' if os.name == 'nt' else 'clear')

    try:
        cols, rows = shutil.get_terminal_size((80, 24))
    except Exception:
        cols, rows = 80, 24

    # Each column tracks: position of head, active flag, trail length
    columns = []
    for _ in range(cols):
        columns.append({
            "active": random.random() < 0.3,
            "head": random.randint(0, rows - 1),
            "speed": random.randint(1, 3),
            "trail": random.randint(4, rows // 2),
            "tick": 0,
        })

    # Screen buffer
    screen = [[" " for _ in range(cols)] for _ in range(rows)]
    brightness = [[0 for _ in range(cols)] for _ in range(rows)]

    GREENS = [
        "\033[38;5;22m",   # darkest
        "\033[38;5;28m",
        "\033[38;5;34m",
        "\033[38;5;40m",
        "\033[38;5;46m",   # brightest
        "\033[97m",        # white (head)
    ]

    print("\033[?25l", end="")  # hide cursor

    try:
        while True:
            # Update columns
            for x in range(cols):
                col = columns[x]

                if not col["active"]:
                    if random.random() < DROP_CHANCE:
                        col["active"] = True
                        col["head"] = 0
                        col["speed"] = random.randint(1, 3)
                        col["trail"] = random.randint(4, rows // 2)
                        col["tick"] = 0
                    continue

                col["tick"] += 1
                if col["tick"] % col["speed"] != 0:
                    continue

                y = col["head"]

                if y < rows:
                    screen[y][x] = get_char()
                    brightness[y][x] = 5  # head = brightest

                # Fade trail
                for i in range(1, col["trail"] + 2):
                    ty = y - i
                    if 0 <= ty < rows:
                        if brightness[ty][x] > 0:
                            brightness[ty][x] -= 1
                        if brightness[ty][x] <= 0:
                            screen[ty][x] = " "

                col["head"] += 1

                if col["head"] - col["trail"] > rows:
                    col["active"] = False

            # Render
            output = "\033[H"  # move cursor to top
            for y in range(rows - 1):
                line = ""
                for x in range(cols):
                    b = brightness[y][x]
                    if b > 0 and screen[y][x] != " ":
                        color_idx = min(b, len(GREENS) - 1)
                        line += f"{GREENS[color_idx]}{screen[y][x]}"
                    else:
                        line += " "
                output += line + "\033[0m\n"

            sys.stdout.write(output)
            sys.stdout.flush()
            time.sleep(SPEED)

    except KeyboardInterrupt:
        print("\033[?25h", end="")  # show cursor
        os.system('cls' if os.name == 'nt' else 'clear')


if __name__ == "__main__":
    main()
