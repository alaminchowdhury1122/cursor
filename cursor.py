import pygame
import sys
import math

# Initialize Pygame
pygame.init()

# Set up the display
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dragon Fire Cursor")

# Colors
BLACK = (0, 0, 0)
RED = (255, 0, 0)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)

# Cursor properties
cursor_size = 20
trail_length = 20
trail = []

# Game loop
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEMOTION:
            # Update cursor position and trail
            mouse_pos = event.pos
            trail.append(mouse_pos)
            if len(trail) > trail_length:
                trail.pop(0)

    # Clear screen
    screen.fill(BLACK)

    # Draw fire trail
    for i, pos in enumerate(trail):
        alpha = int(255 * (1 - i / trail_length))  # Fade effect
        if alpha > 0:
            pygame.draw.circle(screen, (RED[0], RED[1], RED[2], alpha), pos, cursor_size // 2)
            pygame.draw.circle(screen, (ORANGE[0], ORANGE[1], ORANGE[2], alpha), pos, cursor_size // 4)
            pygame.draw.circle(screen, (YELLOW[0], YELLOW[1], YELLOW[2], alpha), pos, cursor_size // 6)

    # Draw dragon head (simplified as a triangle)
    if trail:
        current_pos = trail[-1]
        prev_pos = trail[-2] if len(trail) > 1 else current_pos
        angle = math.atan2(current_pos[1] - prev_pos[1], current_pos[0] - prev_pos[0])
        points = [
            (current_pos[0] + cursor_size * math.cos(angle), current_pos[1] + cursor_size * math.sin(angle)),
            (current_pos[0] + cursor_size * math.cos(angle + 2.5), current_pos[1] + cursor_size * math.sin(angle + 2.5)),
            (current_pos[0] + cursor_size * math.cos(angle - 2.5), current_pos[1] + cursor_size * math.sin(angle - 2.5))
        ]
        pygame.draw.polygon(screen, (139, 69, 19), points)  # Brown color for dragon head

    # Update display
    pygame.display.flip()
    clock.tick(60)  # 60 FPS

pygame.quit()
sys.exit()