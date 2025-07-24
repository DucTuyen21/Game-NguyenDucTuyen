class Card:
    def __init__(self, name, cost, effect, value, description):
        self.name = name
        self.cost = cost
        self.effect = effect
        self.value = value
        self.description = description

def create_player_deck():
    base_cards = [
        Card("Chém Nhanh", 2, "attack", 5, "Gây 5 sát thương"),
        Card("Khiên Thép", 1, "defend", 3, "Tăng 3 giáp"),
        Card("Hồi Máu", 3, "heal", 4, "Hồi 4 máu"),
        Card("Lửa Thiêng", 4, "burn", 3, "Gây 3 sát thương + cháy 2 lượt"),
        Card("Cơn Lốc", 3, "attack_all", 4, "Gây 4 sát thương cho tất cả kẻ thù"),
        Card("Đâm Mạnh", 3, "attack", 7, "Gây 7 sát thương"),
        Card("Tường Lửa", 2, "defend", 4, "Tăng 4 giáp"),
        Card("Phép Hồi Phục", 4, "heal", 6, "Hồi 6 máu"),
        Card("Sấm Sét", 5, "attack", 10, "Gây 10 sát thương"),
        Card("Độc Dược", 3, "poison", 2, "Gây độc 2 sát thương trong 3 lượt"),
        Card("Mũi Tên Băng", 3, "attack", 6, "Gây 6 sát thương + làm chậm"),
        Card("Bùa Hộ Mệnh", 2, "draw", 2, "Rút thêm 2 thẻ"),
        Card("Lời Nguyền", 4, "weaken", 50, "Giảm 50% sát thương kẻ thù trong 2 lượt"),
        Card("Hỏa Cầu", 3, "burn", 5, "Gây 5 sát thương + cháy 1 lượt"),
        Card("Tăng Mana", 2, "mana", 3, "Tăng 3 mana tối đa"),
    ]
    deck = []
    for i in range(50):
        base_card = base_cards[i % len(base_cards)]
        deck.append(Card(
            f"{base_card.name} {i+1}",
            base_card.cost,
            base_card.effect,
            base_card.value,
            base_card.description
        ))
    return deck

def create_enemy_deck():
    base_cards = [
        Card("Vuốt Quái", 2, "attack", 6, "Gây 6 sát thương"),
        Card("Vỏ Cứng", 1, "defend", 4, "Tăng 4 giáp"),
        Card("Hồi Sinh", 3, "heal", 5, "Hồi 5 máu"),
        Card("Hơi Thở Lửa", 4, "burn", 4, "Gây 4 sát thương + cháy 2 lượt"),
        Card("Cơn Thịnh Nộ", 3, "attack_all", 5, "Gây 5 sát thương cho tất cả"),
        Card("Cào Rách", 3, "attack", 8, "Gây 8 sát thương"),
        Card("Tường Đá", 2, "defend", 5, "Tăng 5 giáp"),
        Card("Phép Tái Tạo", 4, "heal", 7, "Hồi 7 máu"),
        Card("Sét Đen", 5, "attack", 12, "Gây 12 sát thương"),
        Card("Độc Rắn", 3, "poison", 3, "Gây độc 3 sát thương trong 3 lượt"),
        Card("Móng Vuốt Băng", 3, "attack", 7, "Gây 7 sát thương + làm chậm"),
        Card("Lời Nguyền Hắc Ám", 4, "weaken", 40, "Giảm 40% sát thương kẻ thù trong 2 lượt"),
        Card("Hỏa Ngục", 3, "burn", 6, "Gây 6 sát thương + cháy 1 lượt"),
        Card("Tăng Sức Mạnh", 2, "mana", 2, "Tăng 2 mana tối đa"),
        Card("Gầm Thét", 2, "draw", 2, "Rút thêm 2 thẻ"),
    ]
    deck = []
    for i in range(50):
        base_card = base_cards[i % len(base_cards)]
        deck.append(Card(
            f"{base_card.name} {i+1}",
            base_card.cost,
            base_card.effect,
            base_card.value,
            base_card.description
        ))
    return deck