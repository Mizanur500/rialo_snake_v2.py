import random
import curses
import time

# --- Rialo Snake: Season 2 ---
# Text-based version for Termux
# Features: XP, Rank, Chaos Mode, Safe Exit

def main(stdscr):
    curses.curs_set(0)
    sh, sw = stdscr.getmaxyx()
    w = curses.newwin(sh, sw, 0, 0)
    w.keypad(1)
    w.timeout(100)

    snake_x = sw//4
    snake_y = sh//2
    snake = [
        [snake_y, snake_x],
        [snake_y, snake_x-1],
        [snake_y, snake_x-2]
    ]
    food = [sh//2, sw//2]
    w.addch(int(food[0]), int(food[1]), '*')

    key = curses.KEY_RIGHT
    xp = 0
    chaos = 0

    def rank(xp):
        if xp < 20:
            return "Noob"
        elif xp < 50:
            return "OG"
        elif xp < 100:
            return "Nitroless Legend"
        elif xp < 200:
            return "Mod Orca"
        else:
            return "Rialo God"

    while True:
        w.border()
        w.addstr(0, 2, f" Rialo XP: {xp} | Rank: {rank(xp)} | Q = Quit ")

        next_key = w.getch()
        if next_key in [ord('q'), ord('Q')]:
            break

        key = key if next_key == -1 else next_key

        # Collision detection
        if snake[0][0] in [0, sh-1] or snake[0][1] in [0, sw-1] or snake[0] in snake[1:]:
            w.addstr(sh//2, sw//2 - 10, "💀 GAME OVER 💀")
            w.addstr(sh//2 + 1, sw//2 - 15, f"XP: {xp} | Rank: {rank(xp)} | Chaos: {chaos}")
            w.refresh()
            time.sleep(2)
            break

        new_head = [snake[0][0], snake[0][1]]

        if key == curses.KEY_DOWN:
            new_head[0] += 1
        if key == curses.KEY_UP:
            new_head[0] -= 1
        if key == curses.KEY_LEFT:
            new_head[1] -= 1
        if key == curses.KEY_RIGHT:
            new_head[1] += 1

        snake.insert(0, new_head)

        if snake[0] == food:
            xp += 10
            chaos += random.randint(1, 3)
            food = None
            while food is None:
                nf = [random.randint(1, sh-2), random.randint(1, sw-2)]
                food = nf if nf not in snake else None
            w.addch(food[0], food[1], '*')

            if random.random() < 0.2:
                w.addstr(sh//2, sw//2 - 10, "🌀 Rialo CHAOS MODE! +Speed!")
                w.timeout(max(30, 100 - xp//5))
        else:
            tail = snake.pop()
            w.addch(int(tail[0]), int(tail[1]), ' ')

        w.addch(int(snake[0][0]), int(snake[0][1]), '@')

curses.wrapper(main)
