import pygame
from utils import draw_text, draw_rect, draw_button

def show_page(screen, set_state, gender, update_gender):
    draw_rect(screen, 0, 0, 1200, 600, (128, 128, 128))
    draw_rect(screen, 0, 600, 1200, 200, (0, 0, 0))
    draw_rect(screen, 0, 600, 1200, 200, (139, 69, 19), 2)
    draw_text(screen, "Choose your gender:", 600, 650, (255, 255, 255), size=30, font_name="Arial", center=True)
    gender_buttons = [
        {"text": "Male", "rect": pygame.Rect(500, 700, 100, 40)},
        {"text": "Female", "rect": pygame.Rect(610, 700, 100, 40)},
    ]
    for button in gender_buttons:
        draw_button(screen, button["text"], button["rect"], (139, 69, 19) if button["text"].lower() != gender else (0, 255, 0))
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            for button in gender_buttons:
                if button["rect"].collidepoint(pos):
                    update_gender(button["text"].lower())
                    set_state("story_page8")