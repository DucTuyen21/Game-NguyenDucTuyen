import pygame
import asyncio
import platform
import time
import json
from game import Game
from utils import draw_text, draw_button, draw_slider

# Khởi tạo Pygame
pygame.init()

# Cấu hình màn hình
WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Huyền Thoại Hầm Ngục")


async def main():
    game = None
    state = "menu"  # Trạng thái: menu, enter_name, select_gender, select_difficulty, settings, cutscene, playing, victory, pause_menu, summary
    player_name = ""
    gender = "male"  # Mặc định là nam
    difficulty = "easy"
    volume = 1.0  # Giả lập âm lượng
    story_speed = "medium"  # Tốc độ đọc cốt truyện: slow (5s), medium (3s), fast (1s)
    adult_mode = False  # Chế độ 18+
    game_completed = False  # Kiểm tra game đã hoàn thành
    victory_start_time = 0
    cutscene_start_time = 0
    action_delay = 0  # Delay sau mỗi hành động
    dragging_volume = False
    dragging_story = False
    buttons = [
        {"text": "Chơi", "rect": pygame.Rect(500, 300, 200, 50)},
        {"text": "Tùy chỉnh", "rect": pygame.Rect(500, 360, 200, 50)},
        {"text": "Thoát", "rect": pygame.Rect(500, 420, 200, 50)},
    ]
    gender_buttons = [
        {"text": "Nam", "rect": pygame.Rect(500, 300, 100, 40)},
        {"text": "Nữ", "rect": pygame.Rect(610, 300, 100, 40)},
    ]
    difficulty_buttons = [
        {"text": "Easy", "rect": pygame.Rect(500, 300, 100, 40)},
        {"text": "Normal", "rect": pygame.Rect(610, 300, 100, 40)},
        {"text": "Hard", "rect": pygame.Rect(720, 300, 100, 40)},
        {"text": "Nightmare", "rect": pygame.Rect(830, 300, 100, 40)},
    ]
    settings_buttons = [
        {"text": "Quay lại", "rect": pygame.Rect(500, 480, 200, 50)},
        {"text": "Chế độ 18+: Bật" if not adult_mode else "Chế độ 18+: Tắt", "rect": pygame.Rect(500, 420, 200, 50)},
    ]
    pause_buttons = [
        {"text": "Chơi tiếp", "rect": pygame.Rect(500, 300, 200, 50)},
        {"text": "Quay về menu chính", "rect": pygame.Rect(500, 450, 200, 50)},
    ]
    volume_slider = pygame.Rect(500, 390, 200, 20)  # Thanh kéo âm lượng
    story_slider = pygame.Rect(500, 360, 200, 20)  # Thanh kéo tốc độ cốt truyện

    # Kiểm tra game đã hoàn thành
    try:
        with open("leaderboard.json", "r") as f:
            leaderboard = json.load(f)
        for entry in leaderboard:
            if entry.get("rooms_cleared", 0) >= 50:  # 50 phòng (Ải 5-10)
                game_completed = True
                break
    except:
        leaderboard = []

    while True:
        screen.fill((0, 0, 0))
        if state == "menu":
            draw_text(screen, "Huyền Thoại Hầm Ngục", 450, 200, (255, 255, 255))
            for button in buttons:
                draw_button(screen, button["text"], button["rect"], (0, 255, 0))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    for button in buttons:
                        if button["rect"].collidepoint(pos):
                            if button["text"] == "Chơi":
                                state = "enter_name"
                                player_name = ""
                            elif button["text"] == "Tùy chỉnh":
                                state = "settings"
                            elif button["text"] == "Thoát":
                                return

        elif state == "enter_name":
            draw_text(screen, "Nhập tên nhân vật:", 500, 300, (255, 255, 255))
            draw_text(screen, player_name + "|", 500, 350, (255, 255, 255))
            draw_button(screen, "Xác nhận", pygame.Rect(500, 400, 200, 50), (0, 255, 0))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        player_name = player_name[:-1]
                    elif event.key == pygame.K_RETURN and player_name:
                        state = "select_gender"
                    elif event.unicode.isprintable() and len(player_name) < 20:
                        player_name += event.unicode
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    if pygame.Rect(500, 400, 200, 50).collidepoint(pos) and player_name:
                        state = "select_gender"

        elif state == "select_gender":
            draw_text(screen, f"Tên: {player_name}", 500, 200, (255, 255, 255))
            draw_text(screen, "Chọn giới tính:", 500, 250, (255, 255, 255))
            for button in gender_buttons:
                draw_button(screen, button["text"], button["rect"], (0, 255, 0))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    for button in gender_buttons:
                        if button["rect"].collidepoint(pos):
                            gender = button["text"].lower()
                            state = "select_difficulty"

        elif state == "select_difficulty":
            draw_text(screen, f"Tên: {player_name}", 500, 200, (255, 255, 255))
            draw_text(screen, f"Giới tính: {gender.capitalize()}", 500, 230, (255, 255, 255))
            draw_text(screen, "Chọn độ khó:", 500, 260, (255, 255, 255))
            for button in difficulty_buttons:
                draw_button(screen, button["text"], button["rect"], (0, 255, 0))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    for button in difficulty_buttons:
                        if button["rect"].collidepoint(pos):
                            difficulty = button["text"].lower()
                            game = Game(screen, difficulty, player_name, gender, adult_mode)
                            game.player.draw_card(5)
                            state = "cutscene"
                            cutscene_start_time = time.time()

        elif state == "settings":
            draw_text(screen, "Tùy chỉnh", 500, 200, (255, 255, 255))
            draw_text(screen, f"Tốc độ cốt truyện: {story_speed.capitalize()}", 500, 250, (255, 255, 255))
            draw_slider(screen, story_slider, {"slow": 0.0, "medium": 0.5, "fast": 1.0}[story_speed])
            draw_text(screen, "Chậm", story_slider.x - 40, story_slider.y, (255, 255, 255), size=16)
            draw_text(screen, "Nhanh", story_slider.x + story_slider.width + 10, story_slider.y, (255, 255, 255),
                      size=16)
            settings_buttons[1]["text"] = "Chế độ 18+: Bật" if not adult_mode else "Chế độ 18+: Tắt"
            for button in settings_buttons:
                if button["text"].startswith("Chế độ 18+") and not game_completed:
                    continue
                draw_button(screen, button["text"], button["rect"], (0, 255, 0))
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
                            if button["text"] == "Quay lại":
                                state = "menu"
                            elif button["text"].startswith("Chế độ 18+") and game_completed:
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

        elif state == "cutscene":
            story_duration = {"slow": 5.0, "medium": 3.0, "fast": 1.0}[story_speed]
            game.draw_cutscene()
            if time.time() - cutscene_start_time > story_duration:
                state = "playing"
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    state = "playing"

        elif state == "playing":
            if action_delay > 0:
                action_delay -= 1.0 / 60  # Giảm delay theo frame (60 FPS)
                game.draw()
                pygame.display.flip()
                await asyncio.sleep(1.0 / 60)
                continue

            game.update_time()
            game.draw()
            menu_button = pygame.Rect(1100, 10, 80, 40)
            draw_button(screen, "Menu", menu_button, (0, 255, 0))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.MOUSEBUTTONDOWN and not game.game_over:
                    pos = pygame.mouse.get_pos()
                    if menu_button.collidepoint(pos):
                        state = "pause_menu"
                        continue
                    for i, card in enumerate(game.player.hand):
                        card_rect = pygame.Rect(450 + i * 150, 600, 100, 150)
                        if card_rect.collidepoint(pos):
                            if game.current_room < len(game.rooms):
                                enemy = game.rooms[game.current_room]["enemy"]
                                result = game.player.use_card(card, enemy, [enemy])
                                if result is False:
                                    game.add_notification("Không đủ mana để sử dụng thẻ!")
                                    action_delay = 1.0  # Delay 1 giây
                                    continue
                                if isinstance(result, str):
                                    game.add_notification(result)
                                game.turn += 1
                                game.score += 10
                                game.reset_turn_timer()
                                action_delay = 1.0  # Delay 1 giây
                                for notif in enemy.apply_status_effects():
                                    game.add_notification(notif)
                                if not game.player.hand:
                                    game.player.draw_card(5)
                                    game.add_notification("Rút 5 thẻ mới!")
                                    action_delay = 1.0  # Delay 1 giây
                                if enemy.hp > 0:
                                    notifications = enemy.take_turn(game.player, difficulty)
                                    for notif in notifications:
                                        game.add_notification(notif)
                                    action_delay = 1.0  # Delay 1 giây
                                for notif in game.player.apply_status_effects():
                                    game.add_notification(notif)
                                if enemy.hp <= 0:
                                    game.add_notification(f"Victory! Hạ gục {enemy.name}!")
                                    game.score += game.calculate_room_score()
                                    game.rooms[game.current_room]["time"] = game.room_time
                                    game.room_time = 0
                                    game.current_room += 1
                                    victory_start_time = time.time()
                                    state = "victory"
                                if game.player.hp <= 0:
                                    game.add_notification("Failed! Bạn đã bị hạ gục!")
                                    game.save_leaderboard(game.player.name, game.score, difficulty, game.total_time,
                                                          game.current_room)
                                    game.game_over = True
                                    state = "summary"
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_r and game.game_over:
                    state = "summary"

            # Kiểm tra thời gian chọn thẻ
            if game.check_turn_timer():
                game.add_notification("Hết thời gian! Bỏ qua lượt.")
                if game.current_room < len(game.rooms):
                    enemy = game.rooms[game.current_room]["enemy"]
                    notifications = enemy.take_turn(game.player, difficulty)
                    for notif in notifications:
                        game.add_notification(notif)
                    action_delay = 1.0  # Delay 1 giây
                    for notif in game.player.apply_status_effects():
                        game.add_notification(notif)
                    if game.player.hp <= 0:
                        game.add_notification("Failed! Bạn đã bị hạ gục!")
                        game.save_leaderboard(game.player.name, game.score, difficulty, game.total_time,
                                              game.current_room)
                        game.game_over = True
                        state = "summary"
                game.reset_turn_timer()

            game.player.mana = min(game.player.max_mana, game.player.mana + 1)
            game.player.armor = max(0, game.player.armor - 1)
            if game.current_room < len(game.rooms):
                game.rooms[game.current_room]["enemy"].armor = max(0, game.rooms[game.current_room]["enemy"].armor - 1)

            pygame.display.flip()

        elif state == "victory":
            game.draw_victory()
            if time.time() - victory_start_time > 2:  # Chờ 2 giây
                if game.current_room < len(game.rooms):
                    game.player.draw_card(2)
                    game.add_notification("Rút 2 thẻ cho màn tiếp theo!")
                    state = "cutscene"
                    cutscene_start_time = time.time()
                else:
                    game.save_leaderboard(game.player.name, game.score, difficulty, game.total_time, game.current_room)
                    game.add_notification("Chúc mừng! Bạn đã hoàn thành game!")
                    game.game_over = True
                    game_completed = True
                    state = "summary"
            pygame.display.flip()

        elif state == "pause_menu":
            draw_text(screen, f"Âm lượng: {int(volume * 100)}%", 500, 270, (255, 255, 255))
            draw_slider(screen, volume_slider, volume)
            for button in pause_buttons:
                draw_button(screen, button["text"], button["rect"], (0, 255, 0))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    if volume_slider.collidepoint(pos):
                        dragging_volume = True
                        volume = max(0.0, min(1.0, (pos[0] - volume_slider.x) / volume_slider.width))
                    for button in pause_buttons:
                        if button["rect"].collidepoint(pos):
                            if button["text"] == "Chơi tiếp":
                                state = "playing"
                            elif button["text"] == "Quay về menu chính":
                                state = "menu"
                                game = None
                elif event.type == pygame.MOUSEBUTTONUP:
                    dragging_volume = False
                elif event.type == pygame.MOUSEMOTION and dragging_volume:
                    pos = pygame.mouse.get_pos()
                    volume = max(0.0, min(1.0, (pos[0] - volume_slider.x) / volume_slider.width))

        elif state == "summary":
            game.draw_summary()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    state = "menu"
                    game = None

        await asyncio.sleep(1.0 / 60)  # 60 FPS


if platform.system() == "Emscripten":
    asyncio.ensure_future(main())
else:
    if __name__ == "__main__":
        asyncio.run(main())