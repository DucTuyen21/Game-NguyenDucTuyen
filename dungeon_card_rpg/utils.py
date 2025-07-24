import pygame
import os

def draw_text(screen, text, x, y, color, size=20):
    font = pygame.font.SysFont("arial", size)
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))

def draw_rect(screen, x, y, width, height, color, border):
    pygame.draw.rect(screen, color, pygame.Rect(x, y, width, height), border)

def draw_button(screen, text, rect, color):
    pygame.draw.rect(screen, color, rect)
    draw_text(screen, text, rect.x + 10, rect.y + 10, (0, 0, 0))

def draw_slider(screen, rect, value):
    # Vẽ thanh nền
    pygame.draw.rect(screen, (100, 100, 100), rect)
    # Vẽ phần đã lấp đầy
    filled_width = int(rect.width * value)
    pygame.draw.rect(screen, (0, 255, 0), (rect.x, rect.y, filled_width, rect.height))
    # Vẽ con trượt
    knob_x = rect.x + filled_width - 10
    knob_rect = pygame.Rect(knob_x, rect.y - 5, 20, rect.height + 10)
    pygame.draw.rect(screen, (255, 255, 255), knob_rect)

def draw_image(screen, image_path, x, y, width, height):
    try:
        image = pygame.image.load(os.path.join("assets", image_path))
        image = pygame.transform.scale(image, (width, height))
        screen.blit(image, (x, y))
    except:
        pygame.draw.rect(screen, (100, 100, 100), pygame.Rect(x, y, width, height))
        draw_text(screen, image_path.split('.')[0], x + 10, y + 10, (255, 255, 255))