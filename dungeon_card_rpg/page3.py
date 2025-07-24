import pygame
from utils import draw_text, draw_rect

def show_page(screen, set_state):
    draw_rect(screen, 0, 0, 1200, 600, (128, 128, 128))
    draw_rect(screen, 0, 600, 1200, 200, (0, 0, 0))
    draw_rect(screen, 0, 600, 1200, 200, (139, 69, 19), 2)
    draw_text(screen, "Narrator: You must venture into the dungeons to defeat the evil to get back the sword...", 500, 650, (255, 255, 255), size=30, font_name="Arial", center=True)
    draw_text(screen, "Press Space to continue", 600, 700, (200, 200, 200), size=20, font_name="Arial", center=True)
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            set_state("story_page4")