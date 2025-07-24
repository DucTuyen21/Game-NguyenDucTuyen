import random
import pygame
from utils import draw_text, draw_button


class RoomManager:
    def __init__(self):
        self.rooms = []
        self.current_room = 0
        self.chapter = 1
        self.room_in_chapter = 1
        self.rest_room_indices = []

    def create_rooms(self, difficulty):
        self.rooms = []
        enemy_names = ["Goblin", "Skeleton", "Troll", "Orc", "Zombie", "Slime"]
        boss_names = ["Orc King", "Bat Queen", "Queen Vampire", "Golden Skeleton", "Dark Wraith"]

        for chapter in range(1, 6):
            # Randomly select one room in each chapter to be a rest room (not the boss room)
            rest_room = random.randint(1, 9)
            self.rest_room_indices.append((chapter - 1) * 10 + rest_room - 1)

            for room in range(1, 11):
                if room == 10:
                    hp = random.randint(170, 400)
                    mana = random.randint(10, 20)
                    boss_name = random.choice(boss_names)
                    self.rooms.append({
                        "type": "boss",
                        "enemy": Enemy(boss_name, hp, is_boss=True),
                        "time": 0,
                        "icon": "boss_icon.png"
                    })
                elif (chapter - 1) * 10 + room - 1 in self.rest_room_indices:
                    self.rooms.append({
                        "type": "rest",
                        "time": 0,
                        "icon": "rest_icon.png"
                    })
                else:
                    enemy_name = random.choice(enemy_names)
                    if enemy_name == "Skeleton":
                        hp = random.randint(30, 50)
                    elif enemy_name == "Troll":
                        hp = random.randint(50, 70)
                    elif enemy_name == "Orc":
                        hp = random.randint(60, 70)
                    elif enemy_name == "Zombie":
                        hp = random.randint(45, 50)
                    elif enemy_name == "Slime":
                        hp = random.randint(20, 30)
                    else:
                        hp = 20 + chapter * 5
                    mana = random.randint(10, 15)
                    self.rooms.append({
                        "type": "enemy",
                        "enemy": Enemy(enemy_name, hp, max_mana=mana),
                        "time": 0,
                        "icon": f"enemy_{enemy_name.lower().replace(' ', '_')}_icon.png"
                    })

    def draw_progression(self, screen, current_room):
        self.chapter = current_room // 10 + 1
        self.room_in_chapter = current_room % 10 + 1
        segment_width = 80
        start_x = (1200 - 10 * segment_width) // 2  # Center the progression bar
        y = 50

        for i in range(10):
            x = start_x + i * segment_width
            color = (100, 100, 100) if i >= self.room_in_chapter - 1 else (255, 255, 255)
            pygame.draw.rect(screen, color, (x, y, segment_width - 10, 20))
            if i < self.room_in_chapter - 1 and (self.chapter - 1) * 10 + i in self.rest_room_indices:
                draw_image(screen, self.rooms[(self.chapter - 1) * 10 + i]["icon"], x + 10, y - 30, 30, 30)
            elif i < self.room_in_chapter - 1:
                draw_image(screen, self.rooms[(self.chapter - 1) * 10 + i]["icon"], x + 10, y - 30, 30, 30)

        # Draw arrow for current room
        arrow_x = start_x + (self.room_in_chapter - 1) * segment_width + segment_width // 2
        pygame.draw.polygon(screen, (255, 0, 0), [(arrow_x, y + 30), (arrow_x - 10, y + 50), (arrow_x + 10, y + 50)])

    def handle_rest_room(self, player, screen):
        buttons = [
            {"text": "Full Heal (50% Chance)", "rect": pygame.Rect(400, 300, 200, 50)},
            {"text": "50% HP Heal (100%)", "rect": pygame.Rect(400, 360, 200, 50)},
            {"text": "50% MP Heal (100%)", "rect": pygame.Rect(400, 420, 200, 50)},
        ]
        draw_text(screen, "Rest Room - Choose an Option", 400, 250, (255, 255, 255))
        for button in buttons:
            draw_button(screen, button["text"], button["rect"], (0, 255, 0))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                for button in buttons:
                    if button["rect"].collidepoint(pos):
                        if button["text"] == "Full Heal (50% Chance)":
                            if random.random() < 0.5:
                                player.hp = player.max_hp
                                player.mana = player.max_mana
                                return ["Player fully healed HP and MP!"], False
                            else:
                                return ["Failed to heal! Prepare to fight!"], True
                        elif button["text"] == "50% HP Heal (100%)":
                            player.hp = min(player.max_hp, player.hp + player.max_hp // 2)
                            return ["Player healed 50% HP!"], False
                        elif button["text"] == "50% MP Heal (100%)":
                            player.mana = min(player.max_mana, player.mana + player.max_mana // 2)
                            return ["Player restored 50% MP!"], False
        return [], False


from enemy import Enemy
from utils import draw_image