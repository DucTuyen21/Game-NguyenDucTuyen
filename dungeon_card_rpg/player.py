import random
from card import create_player_deck

class Player:
    def __init__(self, name, hp, mana, gender):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.mana = mana
        self.max_mana = mana
        self.armor = 0
        self.gender = gender  # Nam hoặc nữ
        self.deck = create_player_deck()
        self.hand = []
        self.status_effects = {}

    def draw_card(self, num_cards=1):
        for _ in range(num_cards):
            if self.deck:
                card = random.choice(self.deck)
                self.hand.append(card)
                self.deck.remove(card)

    def use_card(self, card, target, enemies):
        if self.mana >= card.cost:
            self.mana -= card.cost
            if card.effect == "attack":
                actual_damage = max(0, card.value - target.armor)
                target.hp -= actual_damage
                self.hand.remove(card)
                return f"{self.name} sử dụng {card.name}, gây {actual_damage} sát thương!"
            elif card.effect == "attack_all":
                for enemy in enemies:
                    actual_damage = max(0, card.value - enemy.armor)
                    enemy.hp -= actual_damage
                self.hand.remove(card)
                return f"{self.name} sử dụng {card.name}, gây {actual_damage} sát thương cho tất cả!"
            elif card.effect == "defend":
                self.armor += card.value
                self.hand.remove(card)
                return f"{self.name} sử dụng {card.name}, tăng {card.value} giáp!"
            elif card.effect == "heal":
                self.hp = min(self.max_hp, self.hp + card.value)
                self.hand.remove(card)
                return f"{self.name} sử dụng {card.name}, hồi {card.value} máu!"
            elif card.effect == "burn":
                actual_damage = max(0, card.value - target.armor)
                target.hp -= actual_damage
                target.status_effects["burn"] = [2, 2]
                self.hand.remove(card)
                return f"{self.name} sử dụng {card.name}, gây {actual_damage} sát thương + cháy!"
            elif card.effect == "poison":
                target.status_effects["poison"] = [card.value, 3]
                self.hand.remove(card)
                return f"{self.name} sử dụng {card.name}, gây độc!"
            elif card.effect == "draw":
                self.draw_card(card.value)
                self.hand.remove(card)
                return f"{self.name} sử dụng {card.name}, rút {card.value} thẻ!"
            elif card.effect == "mana":
                self.max_mana += card.value
                self.mana += card.value
                self.hand.remove(card)
                return f"{self.name} sử dụng {card.name}, tăng {card.value} mana tối đa!"
            elif card.effect == "weaken":
                target.status_effects["weaken"] = [card.value, 2]
                self.hand.remove(card)
                return f"{self.name} sử dụng {card.name}, giảm sát thương kẻ thù!"
            return True
        return False

    def apply_status_effects(self):
        notifications = []
        for effect, (value, turns) in list(self.status_effects.items()):
            if effect == "burn":
                self.hp -= value
                notifications.append(f"{self.name} chịu {value} sát thương từ cháy!")
            elif effect == "poison":
                self.hp -= value
                notifications.append(f"{self.name} chịu {value} sát thương từ độc!")
            self.status_effects[effect][1] -= 1
            if self.status_effects[effect][1] <= 0:
                del self.status_effects[effect]
        return notifications