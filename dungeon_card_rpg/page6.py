import pygame
from utils import draw_text, draw_rect

def show_page(screen, set_state, player_name, update_name):
    draw_rect(screen, 0, 0, 1200, 600, (128, 128, 128))
    draw_rect(screen, 0, 600, 1200, 200, (0, 0, 0))
    draw_rect(screen, 0, 600, 1200, 200, (139, 69, 19), 2)
    draw_text(screen, "Enter your name:", 600, 650, (255, 255, 255), size=30, font_name="Arial", center=True)
    draw_text(screen, player_name if player_name else "Type here...", 600, 700, (255, 255, 255), size=30, font_name="Arial", center=True)
    draw_text(screen, "Type your name and press Enter", 600, 750, (200, 200, 200), size=20, font_name="Arial", center=True)
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN and player_name:
                set_state("story_page7")
            elif event.key == pygame.K_BACKSPACE:
                update_name(player_name[:-1])
            elif event.unicode.isprintable() and len(player_name) < 20:
                update_name(player_name + event.unicode)