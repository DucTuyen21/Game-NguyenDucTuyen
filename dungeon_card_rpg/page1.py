import pygame
from utils import draw_text, draw_rect

def show_page(screen, set_state):
    # Phần trên: Nền xám
    draw_rect(screen, 0, 0, 1200, 600, (128, 128, 128))
    # Phần dưới: Nền đen với viền nâu
    draw_rect(screen, 0, 600, 1200, 200, (0, 0, 0))
    draw_rect(screen, 0, 600, 1200, 200, (139, 69, 19), border_thickness=2)  # Viền nâu
    # Lời thoại
    draw_text(screen, "Narrator: You are a hero reincarnated to the land of Ottovia...", 400, 650, (255, 255, 255), size=30, font_name="Arial", center=True)
    draw_text(screen, "Press Space to continue", 600, 700, (200, 200, 200), size=20, font_name="Arial", center=True)
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            set_state("story_page2")