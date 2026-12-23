"""An animated starfield for the terminal. Press Ctrl+C to exit."""

import argparse
import random
import shutil
import sys
import time


def animate(frames: int = 0) -> None:
    width, height = shutil.get_terminal_size((80, 24))
    width = max(10, width - 1)
    height = max(4, height - 2)
    stars = [
        [random.randrange(width), random.randrange(height), random.randint(1, 3)]
        for _ in range(max(20, width * height // 12))
    ]
    colors = {1: "\033[90m", 2: "\033[96m", 3: "\033[97m"}
    reset = "\033[0m"
    frame = 0

    try:
        sys.stdout.write("\033[2J\033[?25l")
        while frames == 0 or frame < frames:
            grid = [[" " for _ in range(width)] for _ in range(height)]
            for star in stars:
                x, y, speed = star
                symbol = random.choice((".", "+", "*")) if speed == 3 else "."
                grid[y][x] = colors[speed] + symbol + reset
                star[0] -= speed
                if star[0] < 0:
                    star[0] = width - 1
                    star[1] = random.randrange(height)

            picture = "\n".join("".join(row) for row in grid)
            sys.stdout.write("\033[H" + picture + "\n  STARFIELD | Ctrl+C to exit\033[K")
            sys.stdout.flush()
            frame += 1
            time.sleep(0.06)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write(reset + "\033[?25h\n")
        sys.stdout.flush()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Animate a terminal starfield")
    parser.add_argument("--frames", type=int, default=0, help="Stop after this many frames (0 = unlimited)")
    args = parser.parse_args()
    if args.frames < 0:
        parser.error("--frames must be non-negative")
    animate(args.frames)
