import random
from card import create_enemy_deck

class Enemy:
    def __init__(self, name, hp, is_boss=False, max_mana=None):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.mana = max_mana if max_mana else (10 if is_boss else random.randint(10, 15))
        self.max_mana = self.mana
        self.armor = 0
        self.is_boss = is_boss
        self.deck = create_enemy_deck()
        self.hand = []
        self.status_effects = {}
        self.draw_card(3)

    def draw_card(self, num_cards=1):
        for _ in range(num_cards):
            if self.deck:
                card = random.choice(self.deck)
                self.hand.append(card)
                self.deck.remove(card)

    def take_turn(self, target, difficulty):
        self.mana = min(self.max_mana, self.mana + 1)
        self.draw_card(1)
        card = self.choose_card(target, difficulty)
        if card and self.mana >= card.cost:
            notifications = self.use_card(card, target, [target])
            return notifications if notifications else []
        return [f"{self.name} skipped turn."]

    def choose_card(self, target, difficulty):
        if not self.hand:
            return None
        if difficulty == "easy":
            return random.choice(self.hand)
        elif difficulty == "normal":
            if target.hp < target.max_hp // 2:
                attack_cards = [card for card in self.hand if card.effect in ["attack", "attack_all", "burn", "poison"]]
                return random.choice(attack_cards) if attack_cards else random.choice(self.hand)
            return random.choice(self.hand)
        elif difficulty == "hard":
            if target.hp < target.max_hp // 2:
                attack_cards = [card for card in self.hand if card.effect in ["attack", "attack_all", "burn", "poison"]]
                return max(attack_cards, key=lambda c: c.value, default=random.choice(self.hand))
            elif self.hp < self.max_hp // 2:
                heal_cards = [card for card in self.hand if card.effect == "heal"]
                return random.choice(heal_cards) if heal_cards else random.choice(self.hand)
            return random.choice(self.hand)
        else:  # Nightmare
            if target.hp < target.max_hp // 3:
                attack_cards = [card for card in self.hand if card.effect in ["attack", "attack_all", "burn", "poison"]]
                return max(attack_cards, key=lambda c: c.value, default=random.choice(self.hand))
            elif self.hp < self.max_hp // 2:
                heal_cards = [card for card in self.hand if card.effect == "heal"]
                return random.choice(heal_cards) if heal_cards else random.choice(self.hand)
            elif target.armor > 0:
                weaken_cards = [card for card in self.hand if card.effect == "weaken"]
                return random.choice(weaken_cards) if weaken_cards else random.choice(self.hand)
            return max(self.hand, key=lambda c: c.value)

    def use_card(self, card, target, targets):
        self.mana -= card.cost
        if card.effect == "attack":
            actual_damage = max(0, card.value - target.armor)
            target.hp -= actual_damage
            return [f"{self.name} used {card.name}, dealing {actual_damage} damage!"]
        elif card.effect == "attack_all":
            for t in targets:
                actual_damage = max(0, card.value - t.armor)
                t.hp -= actual_damage
            return [f"{self.name} used {card.name}, dealing {actual_damage} damage to all!"]
        elif card.effect == "defend":
            self.armor += card.value
            return [f"{self.name} used {card.name}, gaining {card.value} armor!"]
        elif card.effect == "heal":
            self.hp = min(self.max_hp, self.hp + card.value)
            return [f"{self.name} used {card.name}, restoring {card.value} HP!"]
        elif card.effect == "burn":
            actual_damage = max(0, card.value - target.armor)
            target.hp -= actual_damage
            target.status_effects["burn"] = [2, 2]
            return [f"{self.name} used {card.name}, dealing {actual_damage} damage + burn!"]
        elif card.effect == "poison":
            target.status_effects["poison"] = [card.value, 3]
            return [f"{self.name} used {card.name}, applying poison!"]
        elif card.effect == "draw":
            self.draw_card(card.value)
            return [f"{self.name} used {card.name}, drawing {card.value} cards!"]
        elif card.effect == "mana":
            self.max_mana += card.value
            self.mana += card.value
            return [f"{self.name} used {card.name}, increasing max mana by {card.value}!"]
        elif card.effect == "weaken":
            target.status_effects["weaken"] = [card.value, 2]
            return [f"{self.name} used {card.name}, reducing enemy damage!"]
        self.hand.remove(card)
        return []

    def apply_status_effects(self):
        notifications = []
        for effect, (value, turns) in list(self.status_effects.items()):
            if effect == "burn":
                self.hp -= value
                notifications.append(f"{self.name} took {value} damage from burn!")
            elif effect == "poison":
                self.hp -= value
                notifications.append(f"{self.name} took {value} damage from poison!")
            self.status_effects[effect][1] -= 1
            if self.status_effects[effect][1] <= 0:
                del self.status_effects[effect]
        return notifications