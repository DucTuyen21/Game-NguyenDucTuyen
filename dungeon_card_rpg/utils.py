import pygame

def draw_text(surface, text, x, y, color, size=30, font_name="Arial", center=False):
    font = pygame.font.SysFont(font_name, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)
    surface.blit(text_surface, text_rect)

def draw_button(surface, text, rect, color):
    pygame.draw.rect(surface, color, rect)
    draw_text(surface, text, rect.centerx, rect.centery, (255, 255, 255), size=20, center=True)

def draw_slider(surface, rect, value):
    pygame.draw.rect(surface, (100, 100, 100), rect)
    fill_width = int(rect.width * value)
    pygame.draw.rect(surface, (139, 69, 19), (rect.x, rect.y, fill_width, rect.height))

def draw_image(surface, image_path, x, y, width, height, brightness=1.0):
    try:
        image = pygame.image.load(image_path).convert_alpha()
        image = pygame.transform.scale(image, (width, height))
        # Apply brightness (simple multiplication, adjust as needed)
        if brightness != 1.0:
            image_array = pygame.surfarray.array3d(image)
            image_array = (image_array * brightness).clip(0, 255).astype(pygame.surfarray.get_array_type(image))
            image = pygame.surfarray.make_surface(image_array)
        surface.blit(image, (x, y))
    except:
        pygame.draw.rect(surface, (128, 128, 128), (x, y, width, height))  # Gray fallback

def draw_rect(surface, x, y, width, height, color, border_thickness=0):
    rect = pygame.Rect(x, y, width, height)
    s = pygame.Surface((width, height), pygame.SRCALPHA)
    if border_thickness > 0:
        pygame.draw.rect(s, color, (0, 0, width, height), border_thickness)  # Vẽ viền
    else:
        pygame.draw.rect(s, color, (0, 0, width, height))  # Vẽ hình đầy đủ
    surface.blit(s, rect)