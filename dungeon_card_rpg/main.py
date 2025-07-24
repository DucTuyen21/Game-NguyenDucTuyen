import pygame
import asyncio
import platform
import time
import json
import random
import importlib
from game import Game
from utils import draw_text, draw_button, draw_slider, draw_image, draw_rect

pygame.init()
pygame.mixer.init()  # Khởi tạo mixer để phát âm thanh
WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dungeon Legends")

async def main():
    game = None
    state = "menu"  # Bắt đầu từ menu chính
    player_name = ""
    gender = ""
    difficulty = ""
    volume = 1.0
    story_speed = "medium"
    adult_mode = False
    victory_start_time = 0
    cutscene_start_time = 0
    announcement_start_time = 0
    action_delay = 0
    dragging_volume = False
    dragging_story = False
    menu_soundtrack = None  # Biến để lưu trạng thái nhạc menu
    soundtrack = None  # Biến để lưu trạng thái nhạc cốt truyện

    # Biến cho animation nhân vật
    player_state = "idle"  # Trạng thái ban đầu
    idle_frame = 0  # Frame hiện tại của animation idle
    attack_frame = 0  # Frame hiện tại của animation attack
    attack_step = 0  # Bước của animation attack (0: idle, 1: chém, 2: quay về)
    last_frame_time = time.time()  # Thời gian cập nhật frame cuối cùng
    frame_delay = 0.2  # Giảm độ trễ để animation mượt hơn
    attack_duration = 0.4  # Tổng thời gian animation attack

    buttons = [
        {"text": "Play", "rect": pygame.Rect(995, 370, 200, 50)},
        {"text": "Settings", "rect": pygame.Rect(995, 430, 200, 50)},
        {"text": "Exit", "rect": pygame.Rect(995, 490, 200, 50)},
    ]
    gender_buttons = [
        {"text": "Male", "rect": pygame.Rect(500, 300, 100, 40)},
        {"text": "Female", "rect": pygame.Rect(610, 300, 100, 40)},
    ]
    difficulty_buttons = [
        {"text": "Easy", "rect": pygame.Rect(500, 300, 100, 40)},
        {"text": "Normal", "rect": pygame.Rect(610, 300, 100, 40)},
        {"text": "Hard", "rect": pygame.Rect(720, 300, 100, 40)},
        {"text": "Nightmare", "rect": pygame.Rect(830, 300, 100, 40)},
    ]
    settings_buttons = [
        {"text": "Back", "rect": pygame.Rect(500, 480, 200, 50)},
        {"text": "Adult Mode: On" if not adult_mode else "Adult Mode: Off", "rect": pygame.Rect(500, 420, 200, 50)},
    ]
    pause_buttons = [
        {"text": "Resume", "rect": pygame.Rect(500, 300, 200, 50)},
        {"text": "Main Menu", "rect": pygame.Rect(500, 450, 200, 50)},
    ]
    volume_slider = pygame.Rect(500, 390, 200, 20)
    story_slider = pygame.Rect(500, 360, 200, 20)

    story_pages = {
        "story_page1": lambda: __import__("page1").show_page(screen, set_state),
        "story_page2": lambda: __import__("page2").show_page(screen, set_state),
        "story_page3": lambda: __import__("page3").show_page(screen, set_state),
        "story_page4": lambda: __import__("page4").show_page(screen, set_state),
        "story_page5": lambda: __import__("page5").show_page(screen, set_state),
        "story_page6": lambda: __import__("page6").show_page(screen, set_state, player_name, update_name),
        "story_page7": lambda: __import__("page7").show_page(screen, set_state, gender, update_gender),
        "story_page8": lambda: __import__("page8").show_page(screen, set_state, difficulty, update_difficulty),
        "story_page9": lambda: __import__("page9").show_page(screen, set_state),
        "story_page10": lambda: __import__("page10").show_page(screen, set_state, player_name),
        "story_page11": lambda: __import__("page11").show_page(screen, set_state),
        "story_page12": lambda: __import__("page12").show_page(screen, set_state, player_name),
    }

    def set_state(new_state):
        nonlocal state, menu_soundtrack, soundtrack
        state = new_state
        if state != "menu" and menu_soundtrack:
            pygame.mixer.music.stop()
            menu_soundtrack = None
        if not state.startswith("story_") and soundtrack:
            pygame.mixer.music.stop()
            soundtrack = None

    def update_name(new_name):
        nonlocal player_name
        player_name = new_name

    def update_gender(new_gender):
        nonlocal gender
        gender = new_gender

    def update_difficulty(new_difficulty):
        nonlocal difficulty
        difficulty = new_difficulty

    def update_player_state(state):
        nonlocal player_state, idle_frame, attack_frame, attack_step
        player_state = state
        if state != "idle":
            idle_frame = 0
        if state != "attack":
            attack_frame = 0
            attack_step = 0

    def draw_player(x, y, width, height):
        nonlocal idle_frame, attack_frame, attack_step, last_frame_time
        current_time = time.time()
        if player_state == "idle":
            if current_time - last_frame_time >= frame_delay:
                idle_frame = (idle_frame + 1) % 2
                last_frame_time = current_time
            image_path = f"assets/characters/male_idle{idle_frame + 1}.png"
            draw_image(screen, image_path, x, y, width, height, brightness=1.0)
        elif player_state == "attack":
            if current_time - last_frame_time >= frame_delay:
                if attack_step == 0:
                    attack_frame = 1
                    attack_step = 1
                elif attack_step == 1:
                    attack_frame = 2
                    attack_step = 2
                elif attack_step == 2 and attack_frame == 2:
                    attack_frame = 0
                    attack_step = 0
                    update_player_state("idle")
                last_frame_time = current_time
            image_path = f"assets/characters/male_attack{attack_frame}.png" if attack_frame > 0 else f"assets/characters/male_idle1.png"
            if attack_step == 1:
                x_target = 950
                x = min(x + (x_target - x) * 0.1, x_target)
            elif attack_step == 2:
                x_target = 100
                x = max(x - (x - x_target) * 0.1, x_target)
            draw_image(screen, image_path, x, y, width, height, brightness=1.0)
        elif player_state == "hurt":
            draw_image(screen, "assets/characters/male_hurt.png", x, y, width, height, brightness=1.0)
        elif player_state == "dead":
            draw_image(screen, "assets/characters/male_dead.png", x, y, width, height, brightness=1.0)

    while True:
        if state == "menu":
            try:
                draw_image(screen, "assets/main_screen.jpg", 0, 0, WIDTH, HEIGHT, brightness=1.0)
                draw_image(screen, "assets/logo.png", 795, 150, 400, 200, brightness=1.0)
            except pygame.error as e:
                print(f"Error loading menu images: {e}")
                screen.fill((0, 0, 0))
                draw_text(screen, "Error: Missing assets/main_screen.jpg or assets/logo.png", 600, 400, (255, 0, 0), size=30, font_name="Arial", center=True)
            for button in buttons:
                draw_button(screen, button["text"], button["rect"], (139, 69, 19))
            if not (player_name and gender and difficulty):
                draw_text(screen, "", 600, 600, (255, 0, 0), size=24, font_name="Arial", center=True)
            pygame.display.flip()

            if menu_soundtrack is None:
                try:
                    pygame.mixer.music.load("assets/soundtrack/main_sound.mp3")
                    pygame.mixer.music.set_volume(volume)
                    pygame.mixer.music.play(-1)
                    menu_soundtrack = True
                except pygame.error as e:
                    print(f"Error loading menu soundtrack: {e}")
                    menu_soundtrack = False

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    for button in buttons:
                        if button["rect"].collidepoint(pos):
                            if button["text"] == "Play":
                                state = "story_page1"
                            elif button["text"] == "Settings":
                                state = "settings"
                            elif button["text"] == "Exit":
                                return
        elif state.startswith("story_"):
            if soundtrack is None or not pygame.mixer.music.get_busy():
                try:
                    pygame.mixer.music.load("assets/soundtrack/op.mp3")
                    pygame.mixer.music.set_volume(volume)
                    pygame.mixer.music.play(-1)
                    soundtrack = True
                except pygame.error as e:
                    print(f"Error loading soundtrack: {e}")
                    soundtrack = False
            if state in story_pages:
                story_pages[state]()
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
        elif state == "settings":
            draw_text(screen, "Settings", 500, 200, (200, 200, 200), size=30, font_name="Arial", center=True)
            draw_text(screen, f"Story Speed: {story_speed.capitalize()}", 500, 250, (200, 200, 200), size=30, font_name="Arial", center=True)
            draw_slider(screen, story_slider, {"slow": 0.0, "medium": 0.5, "fast": 1.0}[story_speed])
            draw_text(screen, "Slow", story_slider.x - 40, story_slider.y, (200, 200, 200), size=16, font_name="Arial")
            draw_text(screen, "Fast", story_slider.x + story_slider.width + 10, story_slider.y, (200, 200, 200), size=16, font_name="Arial")
            settings_buttons[1]["text"] = "Adult Mode: On" if not adult_mode else "Adult Mode: Off"
            for button in settings_buttons:
                if button["text"].startswith("Adult Mode") and not game_completed:
                    continue
                draw_button(screen, button["text"], button["rect"], (139, 69, 19))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    if story_slider.collidepoint(pos):
                        dragging_story = True
                        value = (pos[0] - story_slider.x) / story_slider.width
                        if value < 0.33:
                            story_speed = "slow"
                        elif value < 0.67:
                            story_speed = "medium"
                        else:
                            story_speed = "fast"
                    for button in settings_buttons:
                        if button["rect"].collidepoint(pos):
                            if button["text"] == "Back":
                                state = "menu"
                            elif button["text"].startswith("Adult Mode") and game_completed:
                                adult_mode = not adult_mode
                elif event.type == pygame.MOUSEBUTTONUP:
                    dragging_story = False
                elif event.type == pygame.MOUSEMOTION and dragging_story:
                    pos = pygame.mouse.get_pos()
                    value = (pos[0] - story_slider.x) / story_slider.width
                    if value < 0.33:
                        story_speed = "slow"
                    elif value < 0.67:
                        story_speed = "medium"
                    else:
                        story_speed = "fast"
        elif state == "room_announcement":
            if game is None:
                if not (player_name and gender and difficulty):
                    state = "menu"
                    pygame.display.flip()
                    continue
                game = Game(screen, difficulty, player_name, gender, adult_mode)
                game.player.draw_card(5)
                announcement_start_time = time.time()
            game.draw_room_announcement()
            if time.time() - announcement_start_time > 2:
                if game.room_manager.rooms[game.current_room]["type"] == "rest":
                    state = "rest_room"
                else:
                    state = "cutscene"
                    cutscene_start_time = time.time()
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    if game.room_manager.rooms[game.current_room]["type"] == "rest":
                        state = "rest_room"
                    else:
                        state = "cutscene"
                        cutscene_start_time = time.time()
        elif state == "rest_room":
            notifications, fight = game.room_manager.handle_rest_room(game.player, screen)
            for notif in notifications:
                game.add_notification(notif)
            if notifications:
                if fight:
                    state = "playing"
                    action_delay = 1.0
                else:
                    game.room_manager.rooms[game.current_room]["time"] = game.room_time
                    game.room_time = 0
                    game.current_room += 1
                    if game.current_room < len(game.room_manager.rooms):
                        state = "room_announcement"
                        announcement_start_time = time.time()
                    else:
                        game.add_notification("Congratulations! You Completed the Game!")
                        game.game_over = True
                        game_completed = True
                        state = "summary"
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
        elif state == "cutscene":
            story_duration = {"slow": 5.0, "medium": 3.0, "fast": 1.0}[story_speed]
            game.draw_cutscene()
            if time.time() - cutscene_start_time > story_duration:
                state = "playing"
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        state = "playing"
                    elif event.key == pygame.K_ESCAPE:
                        state = "pause_menu"
        elif state == "playing":
            if action_delay > 0:
                action_delay -= 1.0 / 60
                game.draw(action_delay)
                pygame.display.flip()
                await asyncio.sleep(1.0 / 60)
                continue
            game.update_time()
            game.draw(action_delay)
            if not game.player.hand:
                game.player.draw_card(5)
                game.add_notification("Drew 5 new cards!")
                action_delay = 1.0
            # Cập nhật trạng thái nhân vật
            if game.player.hp <= 0:
                update_player_state("dead")
            elif any("took damage" in n.lower() for n in game.notifications[-1:]):  # Bị tấn công
                update_player_state("hurt")
            elif any("used card" in n.lower() and any(eff in n.lower() for eff in ["attack", "attack_all"]) for n in game.notifications[-1:]):  # Sử dụng thẻ tấn công
                update_player_state("attack")
            else:
                update_player_state("idle")
            # Vẽ nhân vật và turn
            draw_player(100, 150, 150, 200)  # Vị trí cố định
            draw_text(screen, f"Turn: {game.turn}", 100, 100, (255, 255, 255), size=20, font_name="Arial", center=True)
            if not game.player.hand:
                game.player.draw_card(5)
                game.add_notification("Drew 5 new cards!")
                action_delay = 1.0
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE and not game.game_over:
                    state = "pause_menu"
                elif event.type == pygame.MOUSEBUTTONDOWN and not game.game_over:
                    pos = pygame.mouse.get_pos()
                    if pygame.Rect(1100, 700, 80, 40).collidepoint(pos) and action_delay <= 0:
                        game.add_notification("Player skipped turn!")
                        mana_recovered = random.randint(2, 3)
                        game.player.mana = min(game.player.max_mana, game.player.mana + mana_recovered)
                        game.add_notification(f"Player recovered {mana_recovered} mana!")
                        game.turn += 1
                        action_delay = 1.0
                        if game.current_room < len(game.room_manager.rooms):
                            enemy = game.room_manager.rooms[game.current_room]["enemy"]
                            enemy_mana_recovered = random.randint(2, 3)
                            enemy.mana = min(enemy.max_mana, enemy.mana + enemy_mana_recovered)
                            game.add_notification(f"{enemy.name} recovered {enemy_mana_recovered} mana!")
                            notifications = enemy.take_turn(game.player, difficulty)
                            for notif in notifications:
                                if "damage" in notif.lower():
                                    game.add_notification(f"{game.player.name} took damage!")
                                else:
                                    game.add_notification(notif)
                            action_delay = 1.0
                            for notif in game.player.apply_status_effects():
                                game.add_notification(notif)
                            if game.player.hp <= 0:
                                game.add_notification("Failed! You Were Defeated!")
                                game.game_over = True
                                state = "summary"
                        continue
                    total_cards = len(game.player.hand)
                    start_x = (1200 - total_cards * 150) // 2
                    for i, card in enumerate(game.player.hand):
                        card_rect = pygame.Rect(start_x + i * 150, 600, 100, 150)
                        if card_rect.collidepoint(pos) and action_delay <= 0:
                            if game.current_room < len(game.room_manager.rooms):
                                enemy = game.room_manager.rooms[game.current_room]["enemy"]
                                result = game.player.use_card(card, enemy, [enemy])
                                if result is False:
                                    game.add_notification("Not enough mana to use card!")
                                    action_delay = 1.0
                                    continue
                                if isinstance(result, str):
                                    if "dealing" in result.lower():
                                        game.add_notification(f"{game.player.name} used {card.name} - Attack!")
                                    else:
                                        game.add_notification(result)
                                game.turn += 1
                                game.score += 10
                                action_delay = 1.0
                                for notif in enemy.apply_status_effects():
                                    game.add_notification(notif)
                                if not game.player.hand:
                                    game.player.draw_card(5)
                                    game.add_notification("Drew 5 new cards!")
                                    action_delay = 1.0
                                if enemy.hp > 0:
                                    notifications = enemy.take_turn(game.player, difficulty)
                                    for notif in notifications:
                                        if "damage" in notif.lower():
                                            game.add_notification(f"{game.player.name} took damage!")
                                        else:
                                            game.add_notification(notif)
                                    action_delay = 1.0
                                for notif in game.player.apply_status_effects():
                                    game.add_notification(notif)
                                if enemy.hp <= 0:
                                    game.add_notification(f"Victory! Defeated {enemy.name}!")
                                    game.score += game.calculate_room_score()
                                    game.room_manager.rooms[game.current_room]["time"] = game.room_time
                                    game.room_time = 0
                                    game.current_room += 1
                                    victory_start_time = time.time()
                                    state = "victory"
                                if game.player.hp <= 0:
                                    game.add_notification("Failed! You Were Defeated!")
                                    game.game_over = True
                                    state = "summary"
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_r and game.game_over:
                    state = "summary"
            game.player.mana = min(game.player.max_mana, game.player.mana + 1)
            game.player.armor = max(0, game.player.armor - 1)
            if game.current_room < len(game.room_manager.rooms) and game.room_manager.rooms[game.current_room]["type"] == "enemy":
                game.room_manager.rooms[game.current_room]["enemy"].armor = max(0, game.room_manager.rooms[game.current_room]["enemy"].armor - 1)
            pygame.display.flip()
        elif state == "victory":
            game.draw_victory()
            if time.time() - victory_start_time > 2:
                if game.current_room < len(game.room_manager.rooms):
                    game.player.draw_card(2)
                    game.add_notification("Drew 2 cards for the next room!")
                    state = "room_announcement"
                    announcement_start_time = time.time()
                else:
                    game.add_notification("Congratulations! You Completed the Game!")
                    game.game_over = True
                    game_completed = True
                    state = "summary"
            pygame.display.flip()
        elif state == "pause_menu":
            draw_text(screen, f"Volume: {int(volume * 100)}%", 500, 270, (200, 200, 200), size=30, font_name="Arial", center=True)
            draw_slider(screen, volume_slider, volume)
            for button in pause_buttons:
                draw_button(screen, button["text"], button["rect"], (139, 69, 19))
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    if volume_slider.collidepoint(pos):
                        dragging_volume = True
                        volume = max(0.0, min(1.0, (pos[0] - volume_slider.x) / volume_slider.width))
                        if soundtrack or menu_soundtrack:
                            pygame.mixer.music.set_volume(volume)
                    for button in pause_buttons:
                        if button["rect"].collidepoint(pos):
                            if button["text"] == "Resume":
                                state = "playing"
                            elif button["text"] == "Main Menu":
                                state = "menu"
                                game = None
                                if soundtrack:
                                    pygame.mixer.music.stop()
                                    soundtrack = None
                                if menu_soundtrack:
                                    pygame.mixer.music.stop()
                                    menu_soundtrack = None
                elif event.type == pygame.MOUSEBUTTONUP:
                    dragging_volume = False
                elif event.type == pygame.MOUSEMOTION and dragging_volume:
                    pos = pygame.mouse.get_pos()
                    volume = max(0.0, min(1.0, (pos[0] - volume_slider.x) / volume_slider.width))
                    if soundtrack or menu_soundtrack:
                        pygame.mixer.music.set_volume(volume)
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    state = "playing"
        elif state == "summary":
            game.draw_summary()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    state = "menu"
                    game = None
                    if soundtrack:
                        pygame.mixer.music.stop()
                        soundtrack = None
                    if menu_soundtrack:
                        pygame.mixer.music.stop()
                        menu_soundtrack = None
        await asyncio.sleep(1.0 / 60)

if platform.system() == "Emscripten":
    asyncio.ensure_future(main())
else:
    if __name__ == "__main__":
        asyncio.run(main())