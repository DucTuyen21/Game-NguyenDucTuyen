import pygame
import json
import time
import random
from enemy import Enemy
from player import Player
from utils import draw_text, draw_rect, draw_button, draw_image
from room_manager import RoomManager


class Game:
    def __init__(self, screen, difficulty, player_name, gender, adult_mode):
        self.screen = screen
        self.player = Player(player_name, 50, 10, gender)
        self.difficulty = difficulty
        self.gender = gender
        self.adult_mode = adult_mode
        self.room_manager = RoomManager()
        self.room_manager.create_rooms(difficulty)
        self.current_room = 0
        self.chapter = 1
        self.room_in_chapter = 1
        self.turn = 0
        self.score = 0
        self.total_time = 0
        self.room_time = 0
        self.start_time = time.time()
        self.running = True
        self.game_over = False
        self.notifications = []
        self.state = "room_announcement"
        self.announcement_start_time = time.time()

    def update_time(self):
        current_time = time.time()
        elapsed = current_time - self.start_time
        self.total_time = int(elapsed)
        self.room_time = int(elapsed - sum(room.get("time", 0) for room in self.room_manager.rooms[:self.current_room]))

    def calculate_room_score(self):
        difficulty_multiplier = {"easy": 1, "normal": 2, "hard": 3, "nightmare": 4}
        return 100 + 50 * difficulty_multiplier[self.difficulty] - self.room_time

    def add_notification(self, message):
        self.notifications.append(message)
        if len(self.notifications) > 3:
            self.notifications.pop(0)

    def save_leaderboard(self, player_name, score, difficulty, total_time, rooms_cleared):
        try:
            with open("leaderboard.json", "r") as f:
                leaderboard = json.load(f)
        except:
            leaderboard = []
        leaderboard.append({"name": player_name, "score": score, "difficulty": difficulty, "time": total_time,
                            "rooms_cleared": rooms_cleared})
        leaderboard = sorted(leaderboard, key=lambda x: x["score"], reverse=True)[:5]
        with open("leaderboard.json", "w") as f:
            json.dump(leaderboard, f)

    def load_leaderboard(self):
        try:
            with open("leaderboard.json", "r") as f:
                return json.load(f)
        except:
            return []

    def draw(self, action_delay=0):
        self.screen.fill((0, 0, 0))
        self.chapter = self.current_room // 10 + 1
        self.room_in_chapter = self.current_room % 10 + 1

        # Loại bỏ vẽ nhân vật tĩnh, để main.py xử lý

        # Draw player bars (at fixed position, assuming main.py handles player drawing)
        bar_width = 100
        bar_height = 10
        max_armor = 100
        bar_x = 100 + 25  # Centered below expected player position (100, 150)
        bar_y = 150 + 210  # Below expected player position
        # HP bar
        draw_rect(self.screen, bar_x, bar_y, bar_width, bar_height, (100, 0, 0), 0)
        hp_ratio = max(0, min(1, self.player.hp / self.player.max_hp))
        draw_rect(self.screen, bar_x, bar_y, bar_width * hp_ratio, bar_height, (255, 0, 0), 0)
        draw_text(self.screen, f"{int(self.player.hp)}/{self.player.max_hp}", bar_x - 10, bar_y, (200, 200, 200),
                  size=12, font_name="Arial")
        draw_text(self.screen, "HP", bar_x + bar_width + 5, bar_y, (200, 200, 200), size=12, font_name="Arial")
        # Mana bar
        draw_rect(self.screen, bar_x, bar_y + 20, bar_width, bar_height, (0, 100, 100), 0)
        mana_ratio = max(0, min(1, self.player.mana / self.player.max_mana))
        draw_rect(self.screen, bar_x, bar_y + 20, bar_width * mana_ratio, bar_height, (0, 255, 255), 0)
        draw_text(self.screen, f"{int(self.player.mana)}/{self.player.max_mana}", bar_x - 10, bar_y + 20,
                  (200, 200, 200), size=12, font_name="Arial")
        draw_text(self.screen, "MP", bar_x + bar_width + 5, bar_y + 20, (200, 200, 200), size=12, font_name="Arial")
        # Armor bar
        draw_rect(self.screen, bar_x, bar_y + 40, bar_width, bar_height, (100, 100, 100), 0)
        armor_ratio = max(0, min(1, self.player.armor / max_armor))
        draw_rect(self.screen, bar_x, bar_y + 40, bar_width * armor_ratio, bar_height, (255, 255, 255), 0)
        draw_text(self.screen, f"{int(self.player.armor)}", bar_x - 10, bar_y + 40, (200, 200, 200), size=12,
                  font_name="Arial")
        draw_text(self.screen, "DEF", bar_x + bar_width + 5, bar_y + 40, (200, 200, 200), size=12, font_name="Arial")

        # Draw enemy
        if self.current_room < len(self.room_manager.rooms) and self.room_manager.rooms[self.current_room]["type"] == "enemy":
            enemy = self.room_manager.rooms[self.current_room]["enemy"]
            enemy_x = 950
            enemy_y = 150
            draw_image(self.screen, f"enemy_{enemy.name.lower().replace(' ', '_')}.png", enemy_x, enemy_y, 150, 200)
            # Draw enemy bars (below character, centered)
            bar_x = enemy_x + 25
            bar_y = enemy_y + 210
            draw_rect(self.screen, bar_x, bar_y, bar_width, bar_height, (100, 0, 0), 0)
            enemy_hp_ratio = max(0, min(1, enemy.hp / enemy.max_hp))
            draw_rect(self.screen, bar_x, bar_y, bar_width * enemy_hp_ratio, bar_height, (255, 0, 0), 0)
            draw_text(self.screen, f"{int(enemy.hp)}/{enemy.max_hp}", bar_x - 10, bar_y, (200, 200, 200), size=12,
                      font_name="Arial")
            draw_text(self.screen, "HP", bar_x + bar_width + 5, bar_y, (200, 200, 200), size=12, font_name="Arial")

            draw_rect(self.screen, bar_x, bar_y + 20, bar_width, bar_height, (0, 100, 100), 0)
            enemy_mana_ratio = max(0, min(1, enemy.mana / enemy.max_mana))
            draw_rect(self.screen, bar_x, bar_y + 20, bar_width * enemy_mana_ratio, bar_height, (0, 255, 255), 0)
            draw_text(self.screen, f"{int(enemy.mana)}/{enemy.max_mana}", bar_x - 10, bar_y + 20, (200, 200, 200),
                      size=12, font_name="Arial")
            draw_text(self.screen, "MP", bar_x + bar_width + 5, bar_y + 20, (200, 200, 200), size=12, font_name="Arial")

            draw_rect(self.screen, bar_x, bar_y + 40, bar_width, bar_height, (100, 100, 100), 0)
            enemy_armor_ratio = max(0, min(1, enemy.armor / max_armor))
            draw_rect(self.screen, bar_x, bar_y + 40, bar_width * enemy_armor_ratio, bar_height, (255, 255, 255), 0)
            draw_text(self.screen, f"{int(enemy.armor)}", bar_x - 10, bar_y + 40, (200, 200, 200), size=12,
                      font_name="Arial")
            draw_text(self.screen, "DEF", bar_x + bar_width + 5, bar_y + 40, (200, 200, 200), size=12,
                      font_name="Arial")

        # Draw room progression
        self.room_manager.draw_progression(self.screen, self.current_room)

        # Draw room info
        draw_text(self.screen, f"Room {self.chapter}-{self.room_in_chapter}", 50, 130, (200, 200, 200), size=24,
                  font_name="Arial")

        # Draw cards (centered at bottom, text inside)
        total_cards = len(self.player.hand)
        start_x = (1200 - total_cards * 150) // 2
        for i, card in enumerate(self.player.hand):
            card_color = (0, 255, 0) if self.player.mana >= card.cost else (255, 255, 255)
            elemental_border = (255, 215, 0)
            card_x = start_x + i * 150
            card_y = 600
            # Dim card during action_delay
            brightness = 0.5 if action_delay > 0 else 1.0
            draw_rect(self.screen, card_x - 5, card_y - 5, 110, 160, elemental_border, 2)
            draw_image(self.screen, "card_back.png", card_x, card_y, 100, 150, brightness=brightness)
            # Text inside card, dimmed if inactive
            text_color = (card_color[0] * brightness, card_color[1] * brightness, card_color[2] * brightness)
            draw_text(self.screen, f"{card.name}", card_x + 50, card_y + 20, text_color, size=12, font_name="Arial",
                      center=True)
            draw_text(self.screen, f"Mana: {card.cost}", card_x + 50, card_y + 40, text_color, size=10,
                      font_name="Arial", center=True)
            description = card.description[:15] + "..." if len(card.description) > 15 else card.description
            draw_text(self.screen, description, card_x + 50, card_y + 60, text_color, size=10, font_name="Arial",
                      center=True)

        # Draw turn indicator button (bottom-right, above skip turn)
        turn_text = "Player's Turn" if action_delay <= 0 else "Enemy's Turn"
        turn_button = pygame.Rect(1100, 650, 80, 40)
        turn_color = (0, 128, 0) if action_delay <= 0 else (128, 0, 0)
        draw_button(self.screen, turn_text, turn_button, turn_color)

        # Draw skip turn button (bottom-right)
        skip_button = pygame.Rect(1100, 700, 80, 40)
        draw_button(self.screen, "Skip Turn", skip_button, (139, 69, 19))

        # Draw notifications
        for i, notification in enumerate(self.notifications):
            draw_text(self.screen, notification, 10, 500 + i * 20, (200, 200, 200), size=20, font_name="Arial")

        if self.game_over:
            draw_text(self.screen, "You Win! Press R for Summary" if self.current_room >= len(
                self.room_manager.rooms) else "You Lose! Press R for Summary", 600, 400, (200, 200, 200), size=30,
                      font_name="Arial", center=True)

        # Draw leaderboard (top-right, no overlap)
        leaderboard = self.load_leaderboard()
        for i, entry in enumerate(leaderboard):
            draw_text(self.screen,
                      f"{i + 1}. {entry['name']}: {entry['score']} ({entry['difficulty']}, {entry['time']}s)", 900,
                      10 + i * 30, (200, 200, 200), size=20, font_name="Arial")

        pygame.display.flip()

    def draw_victory(self):
        self.screen.fill((0, 0, 0))
        if self.current_room < len(self.room_manager.rooms):
            draw_text(self.screen, f"Victory! Defeated {self.room_manager.rooms[self.current_room - 1]['enemy'].name}!",
                      400, 400,
                      (0, 255, 0), size=40, font_name="Arial", center=True)
        else:
            draw_text(self.screen, "Congratulations! You Completed the Game!", 400, 400, (0, 255, 0), size=40,
                      font_name="Arial", center=True)
        pygame.display.flip()

    def draw_cutscene(self):
        self.screen.fill((0, 0, 0))
        self.chapter = self.current_room // 10 + 1
        self.room_in_chapter = self.current_room % 10 + 1
        if self.adult_mode:
            draw_text(self.screen, f"Adult Content Room {self.chapter}-{self.room_in_chapter} (Placeholder)", 400, 400,
                      (255, 0, 0), size=30, font_name="Arial", center=True)
        else:
            draw_text(self.screen, f"Story Room {self.chapter}-{self.room_in_chapter} (Placeholder)", 400, 400,
                      (200, 200, 200), size=30, font_name="Arial", center=True)
        draw_text(self.screen, "Press Space to Continue", 400, 450, (200, 200, 200), size=20, font_name="Arial",
                  center=True)
        pygame.display.flip()

    def draw_room_announcement(self):
        self.screen.fill((0, 0, 0))
        self.chapter = self.current_room // 10 + 1
        self.room_in_chapter = self.current_room % 10 + 1
        room = self.room_manager.rooms[self.current_room]
        if room["type"] == "rest":
            draw_text(self.screen, f"Rest Room - Room {self.chapter}-{self.room_in_chapter}", 400, 400, (200, 200, 200),
                      size=30, font_name="Arial", center=True)
        else:
            draw_text(self.screen, f"Enemy Coming: {room['enemy'].name} - Room {self.chapter}-{self.room_in_chapter}",
                      400, 400,
                      (200, 200, 200), size=30, font_name="Arial", center=True)
        pygame.display.flip()

    def draw_summary(self):
        self.screen.fill((0, 0, 0))
        draw_text(self.screen, "Summary", 550, 200, (200, 200, 200), size=40, font_name="Arial", center=True)
        draw_text(self.screen, f"Name: {self.player.name}", 500, 250, (200, 200, 200), size=30, font_name="Arial",
                  center=True)
        draw_text(self.screen, f"Gender: {self.gender.capitalize()}", 500, 280, (200, 200, 200), size=30,
                  font_name="Arial", center=True)
        draw_text(self.screen, f"Difficulty: {self.difficulty.capitalize()}", 500, 310, (200, 200, 200), size=30,
                  font_name="Arial", center=True)
        draw_text(self.screen, f"Play Time: {self.total_time}s", 500, 340, (200, 200, 200), size=30, font_name="Arial",
                  center=True)
        draw_text(self.screen, f"Score: {self.score}", 500, 370, (200, 200, 200), size=30, font_name="Arial",
                  center=True)
        draw_text(self.screen, f"Rooms Cleared: {self.current_room}", 500, 400, (200, 200, 200), size=30,
                  font_name="Arial", center=True)
        draw_text(self.screen, "Leaderboard:", 500, 430, (200, 200, 200), size=30, font_name="Arial", center=True)
        leaderboard = self.load_leaderboard()
        for i, entry in enumerate(leaderboard):
            draw_text(self.screen,
                      f"{i + 1}. {entry['name']}: {entry['score']} ({entry['difficulty']}, {entry['time']}s)", 500,
                      460 + i * 30, (200, 200, 200), size=24, font_name="Arial", center=True)
        draw_text(self.screen, "Press R to Return to Menu", 500, 600, (200, 200, 200), size=24, font_name="Arial",
                  center=True)
        pygame.display.flip()