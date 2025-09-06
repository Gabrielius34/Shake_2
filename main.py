import pygame
import random
import os


pygame.init()


WIDTH, HEIGHT = 640, 480
CELL_SIZE = 20


WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLACK = (0, 0, 0)


font = pygame.font.SysFont("Arial", 28, bold=True)


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Змейка")


HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as f:
            try:
                return int(f.read())
            except ValueError:
                return 0
    return 0

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))

def draw_text(text, x, y, color=WHITE):
    label = font.render(text, True, color)
    screen.blit(label, (x, y))

def game_loop(highscore):
    snake = [(100, 100), (80, 100), (60, 100)]
    snake_dir = (CELL_SIZE, 0)
    food = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
    clock = pygame.time.Clock()
    score = 0
    speed = 10
    running = True

    while running:
        clock.tick(speed)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False, score
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and snake_dir != (0, CELL_SIZE):
                    snake_dir = (0, -CELL_SIZE)
                elif event.key == pygame.K_DOWN and snake_dir != (0, -CELL_SIZE):
                    snake_dir = (0, CELL_SIZE)
                elif event.key == pygame.K_LEFT and snake_dir != (CELL_SIZE, 0):
                    snake_dir = (-CELL_SIZE, 0)
                elif event.key == pygame.K_RIGHT and snake_dir != (-CELL_SIZE, 0):
                    snake_dir = (CELL_SIZE, 0)

        
        new_head = (snake[0][0] + snake_dir[0], snake[0][1] + snake_dir[1])
        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            speed = 10 + score // 3
            food = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
        else:
            snake.pop()

        if (
            new_head[0] < 0 or new_head[0] >= WIDTH or
            new_head[1] < 0 or new_head[1] >= HEIGHT or
            new_head in snake[1:]
        ):
            return True, score

     
        screen.fill(BLACK)
        for segment in snake:
            pygame.draw.rect(screen, GREEN, (segment[0], segment[1], CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(screen, RED, (food[0], food[1], CELL_SIZE, CELL_SIZE))

        draw_text(f"Счёт: {score}", 10, 10)
        draw_text(f"Рекорд: {highscore}", WIDTH - 180, 10)

        pygame.display.flip()

def main():
    highscore = load_highscore()

    while True:
        game_over, score = game_loop(highscore)
        if game_over is False:
            break

        if score > highscore:
            highscore = score
            save_highscore(highscore)


        screen.fill(BLACK)
        draw_text("💀 GAME OVER 💀", WIDTH // 2 - 100, HEIGHT // 2 - 60, RED)
        draw_text(f"Твой счёт: {score}", WIDTH // 2 - 80, HEIGHT // 2 - 20, WHITE)
        draw_text(f"Лучший счёт: {highscore}", WIDTH // 2 - 110, HEIGHT // 2 + 20, GREEN)
        draw_text("Нажми [R], чтобы сыграть снова", WIDTH // 2 - 170, HEIGHT // 2 + 60, WHITE)
        draw_text("Или [Q], чтобы выйти", WIDTH // 2 - 140, HEIGHT // 2 + 100, WHITE)
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    waiting = False
                    return
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        waiting = False
                    elif event.key == pygame.K_q:
                        waiting = False
                        return

    pygame.quit()

if __name__ == "__main__":
    main()
