import pygame
import random
import sys

pygame.init()
width, height = 400, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Flappy Bird")

# Colors
white = (255, 255, 255)
blue = (0, 150, 255)
green = (10, 200, 0)
red = (200, 0, 0)

# Clock and font
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 28)

# Bird setup
bird_size = 30
bird_x = 80
bird_y = height // 2
bird_velocity = 0
gravity = 0.6
jump_strength = -10

# Pipe setup
pipe_width = 60
pipe_gap = 150
pipe_list = []
pipe_speed = 4

score = 0

def create_pipe():
    height = random.randint(100, 400)
    top_pipe = pygame.Rect(width, 0, pipe_width, height)
    bottom_pipe = pygame.Rect(width, height + pipe_gap, pipe_width, height)
    return top_pipe, bottom_pipe

# Add first pipe
pipe_list.extend(create_pipe())

running = True
while running:
    screen.fill(blue)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_velocity = jump_strength

    # Bird physics
    bird_velocity += gravity
    bird_y += bird_velocity
    bird = pygame.Rect(bird_x, int(bird_y), bird_size, bird_size)
    pygame.draw.rect(screen, red, bird)

    # Move and draw pipes
    new_pipes = []
    for pipe in pipe_list:
        pipe.x -= pipe_speed
        if pipe.right > 0:
            new_pipes.append(pipe)
        pygame.draw.rect(screen, green, pipe)
    pipe_list = new_pipes

    # Add new pipes
    if len(pipe_list) == 0 or pipe_list[-1].x < width - 200:
        pipe_list.extend(create_pipe())

    # Collision detection
    for pipe in pipe_list:
        if bird.colliderect(pipe):
            text = font.render(f"Game over! Score: {int(score)}", True, white)
            screen.blit(text, (80, height // 2))
            pygame.display.flip()
            pygame.time.wait(2000)
            running = False

    if bird.top <= 0 or bird.bottom >= height:
        text = font.render(f"Game over! Score: {int(score)}", True, white)
        screen.blit(text, (80, height // 2))
        pygame.display.flip()
        pygame.time.wait(2000)
        running = False

    # Score update
    for pipe in pipe_list:
        if pipe.centerx == bird.centerx:
            score += 0.5

    # Display score
    score_text = font.render(f"Score: {int(score)}", True, white)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()
