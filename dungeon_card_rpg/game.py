import pygame
import json
import time
import random
from enemy import Enemy
from player import Player
from utils import draw_text, draw_rect, draw_image


class Game:
    def __init__(self, screen, difficulty, player_name, gender, adult_mode):
        self.screen = screen
        self.player = Player(player_name, 50, 10, gender)
        self.difficulty = difficulty
        self.gender = gender
        self.adult_mode = adult_mode
        self.rooms = self.create_rooms()
        self.current_room = 0
        self.chapter = 1
        self.room_in_chapter = 1
        self.turn = 0
        self.score = 0
        self.total_time = 0
        self.room_time = 0
        self.start_time = time.time()
        self.turn_timer = 15.0  # 15 giây cho mỗi lượt
        self.last_turn_time = time.time()
        self.running = True
        self.game_over = False
        self.notifications = []

    def create_rooms(self):
        rooms = []
        for chapter in range(1, 6):
            for room in range(1, 11):
                if room == 10:
                    rooms.append(
                        {"type": "boss", "enemy": Enemy(f"Boss Chương {chapter}", 50 + chapter * 10, is_boss=True),
                         "time": 0})
                else:
                    enemy_name = random.choice(["Goblin", "Skeleton", "Troll", "Orc"])
                    rooms.append({"type": "enemy", "enemy": Enemy(enemy_name, 20 + chapter * 5), "time": 0})
        return rooms

    def update_time(self):
        current_time = time.time()
        elapsed = current_time - self.start_time
        self.total_time = int(elapsed)
        self.room_time = int(elapsed - sum(room.get("time", 0) for room in self.rooms[:self.current_room]))
        self.turn_timer = max(0.0, self.turn_timer - (current_time - self.last_turn_time))
        self.last_turn_time = current_time

    def check_turn_timer(self):
        return self.turn_timer <= 0

    def reset_turn_timer(self):
        self.turn_timer = 15.0
        self.last_turn_time = time.time()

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

    def draw(self):
        self.screen.fill((0, 0, 0))
        self.chapter = self.current_room // 10 + 1
        self.room_in_chapter = self.current_room % 10 + 1

        # Vẽ nhân vật với giới tính
        draw_image(self.screen, f"player_{self.gender}.png", 100, 200, 150, 200)
        if self.current_room < len(self.rooms):
            enemy = self.rooms[self.current_room]["enemy"]
            draw_image(self.screen, f"enemy_{enemy.name.lower().replace(' ', '_')}.png", 950, 200, 150, 200)
            draw_text(self.screen,
                      f"{enemy.name}: HP={enemy.hp}/{enemy.max_hp}, Mana={enemy.mana}/{enemy.max_mana}, Giáp={enemy.armor}",
                      900, 150, (255, 0, 0))

        draw_text(self.screen,
                  f"{self.player.name}: HP={self.player.hp}/{self.player.max_hp}, Mana={self.player.mana}/{self.player.max_mana}, Giáp={self.player.armor}",
                  50, 150, (255, 255, 255))
        draw_text(self.screen, f"Thời gian: {self.total_time}s", 50, 50, (255, 255, 255))
        draw_text(self.screen, f"Thời gian phòng: {self.room_time}s", 50, 70, (255, 255, 255))
        draw_text(self.screen, f"Thời gian chọn thẻ: {int(self.turn_timer)}s", 50, 90, (255, 255, 255))
        draw_text(self.screen, f"Điểm: {self.score}", 50, 110, (255, 255, 255))
        draw_text(self.screen, f"Ải {self.chapter}-{self.room_in_chapter}", 50, 130, (255, 255, 255))

        for i, card in enumerate(self.player.hand):
            color = (0, 255, 0) if self.player.mana >= card.cost else (255, 255, 255)
            draw_image(self.screen, "card_back.png", 450 + i * 150, 600, 100, 150)
            draw_text(self.screen, f"{card.name}", 460 + i * 150, 610, color)
            draw_text(self.screen, f"Mana: {card.cost}", 460 + i * 150, 630, color)
            draw_text(self.screen, f"{card.description}", 460 + i * 150, 650, color)

        for i, notification in enumerate(self.notifications):
            draw_text(self.screen, notification, 10, 500 + i * 20, (255, 255, 0))

        if self.game_over:
            draw_text(self.screen, "Bạn thắng! Nhấn R để xem tóm tắt" if self.current_room >= len(
                self.rooms) else "Bạn thua! Nhấn R để xem tóm tắt", 600, 400, (255, 255, 255))

        leaderboard = self.load_leaderboard()
        for i, entry in enumerate(leaderboard):
            draw_text(self.screen,
                      f"{i + 1}. {entry['name']}: {entry['score']} ({entry['difficulty']}, {entry['time']}s)", 1000,
                      10 + i * 30, (255, 255, 255))

        pygame.display.flip()

    def draw_victory(self):
        self.screen.fill((0, 0, 0))
        if self.current_room < len(self.rooms):
            draw_text(self.screen, f"Victory! Hạ gục {self.rooms[self.current_room - 1]['enemy'].name}!", 400, 400,
                      (0, 255, 0), size=40)
        else:
            draw_text(self.screen, "Chúc mừng! Bạn đã hoàn thành game!", 400, 400, (0, 255, 0), size=40)
        pygame.display.flip()

    def draw_cutscene(self):
        self.screen.fill((0, 0, 0))
        self.chapter = self.current_room // 10 + 1
        self.room_in_chapter = self.current_room % 10 + 1
        if self.adult_mode:
            draw_text(self.screen, f"Nội dung 18+ Ải {self.chapter}-{self.room_in_chapter} (Placeholder)", 400, 400,
                      (255, 0, 0), size=30)
        else:
            draw_text(self.screen, f"Cốt truyện Ải {self.chapter}-{self.room_in_chapter} (Placeholder)", 400, 400,
                      (255, 255, 255), size=30)
        draw_text(self.screen, "Nhấn Space để tiếp tục", 400, 450, (255, 255, 255), size=20)
        pygame.display.flip()

    def draw_summary(self):
        self.screen.fill((0, 0, 0))
        draw_text(self.screen, "Tóm tắt", 550, 200, (255, 255, 255))
        draw_text(self.screen, f"Tên: {self.player.name}", 500, 250, (255, 255, 255))
        draw_text(self.screen, f"Giới tính: {self.gender.capitalize()}", 500, 280, (255, 255, 255))
        draw_text(self.screen, f"Độ khó: {self.difficulty.capitalize()}", 500, 310, (255, 255, 255))
        draw_text(self.screen, f"Thời gian chơi: {self.total_time}s", 500, 340, (255, 255, 255))
        draw_text(self.screen, f"Điểm: {self.score}", 500, 370, (255, 255, 255))
        draw_text(self.screen, f"Số màn vượt qua: {self.current_room}", 500, 400, (255, 255, 255))
        draw_text(self.screen, "Bảng xếp hạng:", 500, 430, (255, 255, 255))
        leaderboard = self.load_leaderboard()
        for i, entry in enumerate(leaderboard):
            draw_text(self.screen,
                      f"{i + 1}. {entry['name']}: {entry['score']} ({entry['difficulty']}, {entry['time']}s)", 500,
                      460 + i * 30, (255, 255, 255))
        draw_text(self.screen, "Nhấn R để quay lại menu", 500, 600, (255, 255, 255))
        pygame.display.flip()