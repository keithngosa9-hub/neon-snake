import json
import os
from pathlib import Path
import pygame
import random

pygame.init()

CELL = 24
COLS, ROWS = 24, 20
WIDTH = COLS * CELL
HEIGHT = ROWS * CELL + 120

BG = (8, 15, 28)
GRID = (20, 35, 48)
GREEN = (40, 230, 120)
NEON = (150, 255, 185)
RED = (255, 65, 100)
WHITE = (230, 240, 250)
GOLD = (255, 200, 90)
MUTED = (130, 150, 170)

app_data = (
    os.getenv("APPDATA")
    or os.getenv("LOCALAPPDATA")
    or os.getenv("XDG_DATA_HOME")
)
data_dir = Path(app_data) if app_data else Path.home() / ".local" / "share"
score_file = data_dir / "Zambia Digital Solutions" / "Neon Snake" / "high_score.json"

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neon Snake | ZDS")
shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
shade.fill((0, 0, 0, 175))
game_over_shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
game_over_shade.fill((0, 0, 0, 190))

clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 22)
title = pygame.font.SysFont("consolas", 32, bold=True)
small = pygame.font.SysFont("consolas", 14)


def load_high_score():
    try:
        data = json.loads(score_file.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return 0
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        print(f"Could not load high score: {error}")
        return 0

    value = data.get("high_score") if isinstance(data, dict) else None
    if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
        return value
    print("Could not load high score: invalid file format")
    return 0


def save_high_score(value):
    try:
        score_file.parent.mkdir(parents=True, exist_ok=True)
        score_file.write_text(
            json.dumps({"high_score": value}), encoding="utf-8"
        )
    except OSError as error:
        print(f"Could not save high score: {error}")


high_score = load_high_score()


def text(message, x, y, color=WHITE, style=font):
    screen.blit(style.render(message, True, color), (x, y))


def centered_text(message, y, color=WHITE, style=font):
    image = style.render(message, True, color)
    screen.blit(image, image.get_rect(center=(WIDTH // 2, y)))


def can_turn(move, direction, queued_direction):
    return move != (-direction[0], -direction[1]) and move != (
        -queued_direction[0], -queued_direction[1]
    )


def spawn_food(snake):
    available = [
        (x, y)
        for x in range(COLS)
        for y in range(ROWS)
        if (x, y) not in snake
    ]
    return random.choice(available) if available else None


def reset():
    snake = [(12, 10), (11, 10), (10, 10)]
    return snake, (1, 0), spawn_food(snake), 0


snake, direction, food, score = reset()
next_direction = direction
game_over = False
won = False
started = False
paused = False
running = True

controls = {
    pygame.K_UP: (0, -1),
    pygame.K_DOWN: (0, 1),
    pygame.K_LEFT: (-1, 0),
    pygame.K_RIGHT: (1, 0),
    pygame.K_w: (0, -1),
    pygame.K_s: (0, 1),
    pygame.K_a: (-1, 0),
    pygame.K_d: (1, 0),
}

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_SPACE and not started:
                started = True

            if event.key == pygame.K_p and started and not game_over:
                paused = not paused

            if event.key in controls and started and not paused and not game_over:
                move = controls[event.key]
                if can_turn(move, direction, next_direction):
                    next_direction = move

            if event.key == pygame.K_r and game_over:
                snake, direction, food, score = reset()
                next_direction = direction
                game_over = False
                won = False
                started = True
                paused = False

    if not running:
        break

    if started and not paused and not game_over:
        direction = next_direction
        head = (
            snake[0][0] + direction[0],
            snake[0][1] + direction[1]
        )

        eating = head == food
        body = snake if eating else snake[:-1]

        if (
            not 0 <= head[0] < COLS
            or not 0 <= head[1] < ROWS
            or head in body
        ):
            game_over = True
        else:
            snake.insert(0, head)

            if eating:
                score += 10
                if score > high_score:
                    high_score = score
                    save_high_score(high_score)
                food = spawn_food(snake)

                if food is None:
                    won = True
                    game_over = True
            else:
                snake.pop()

    screen.fill(BG)

    text("NEON SNAKE", 20, 12, NEON, title)
    text("ZAMBIA DIGITAL SOLUTIONS", 22, 48, MUTED, small)

    text(f"SCORE: {score:04}", 20, 78, GREEN)
    text(f"BEST: {high_score:04}", 350, 78, GOLD)

    for x in range(0, WIDTH, CELL):
        pygame.draw.line(
            screen, GRID, (x, 120), (x, HEIGHT)
        )

    for y in range(120, HEIGHT, CELL):
        pygame.draw.line(
            screen, GRID, (0, y), (WIDTH, y)
        )

    if food is not None:
        fx = food[0] * CELL + CELL // 2
        fy = food[1] * CELL + 120 + CELL // 2

        pygame.draw.circle(screen, (70, 20, 40), (fx, fy), 12)
        pygame.draw.circle(screen, RED, (fx, fy), 8)
        pygame.draw.circle(
            screen, (255, 180, 190), (fx - 2, fy - 2), 3
        )

    for i, (x, y) in enumerate(snake):
        rect = pygame.Rect(
            x * CELL + 2,
            y * CELL + 122,
            CELL - 4,
            CELL - 4
        )

        color = NEON if i == 0 else GREEN
        pygame.draw.rect(screen, color, rect, border_radius=5)

        if i == 0:
            cx, cy = rect.center
            dx, dy = direction
            for side in (-1, 1):
                ex = cx + dx * 5 - dy * side * 5
                ey = cy + dy * 5 + dx * side * 5
                pygame.draw.circle(screen, WHITE, (ex, ey), 3)
                pygame.draw.circle(
                    screen, BG, (ex + dx, ey + dy), 1
                )

    if not started or paused:
        screen.blit(shade, (0, 0))

        if not started:
            centered_text("NEON SNAKE", 235, NEON, title)
            centered_text("ZAMBIA DIGITAL SOLUTIONS", 275, MUTED, small)
            centered_text("Press SPACE to Start", 325, WHITE)
            centered_text("Move: Arrow Keys or WASD", 365, MUTED, small)
            centered_text("P: Pause / Resume    ESC: Exit", 390, MUTED, small)
        else:
            centered_text("PAUSED", HEIGHT // 2 - 15, NEON, title)
            centered_text("Press P to Resume", HEIGHT // 2 + 25, WHITE, small)

    if game_over:
        screen.blit(game_over_shade, (0, 0))

        centered_text(
            "YOU WIN!" if won else "GAME OVER",
            HEIGHT // 2 - 65, NEON if won else RED, title
        )
        centered_text(f"FINAL SCORE: {score}", HEIGHT // 2 - 10)
        centered_text("Press R to restart", HEIGHT // 2 + 35, NEON)
        centered_text("Press ESC to exit", HEIGHT // 2 + 75, MUTED)

    pygame.display.flip()
    clock.tick(min(8 + score // 30, 22))

pygame.quit()