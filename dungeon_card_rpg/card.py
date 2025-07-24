class Card:
    def __init__(self, name, cost, effect, value, description):
        self.name = name
        self.cost = cost
        self.effect = effect
        self.value = value
        self.description = description

def create_player_deck():
    base_cards = [
        Card("Swift Strike", 2, "attack", 5, "Deal 5 damage"),
        Card("Steel Shield", 1, "defend", 3, "Gain 3 armor"),
        Card("Heal", 3, "heal", 4, "Restore 4 HP"),
        Card("Sacred Flame", 4, "burn", 3, "Deal 3 damage + burn for 2 turns"),
        Card("Whirlwind", 3, "attack_all", 4, "Deal 4 damage to all enemies"),
        Card("Heavy Strike", 3, "attack", 7, "Deal 7 damage"),
        Card("Fire Wall", 2, "defend", 4, "Gain 4 armor"),
        Card("Restoration", 4, "heal", 6, "Restore 6 HP"),
        Card("Lightning Bolt", 5, "attack", 10, "Deal 10 damage"),
        Card("Poison", 3, "poison", 2, "Deal 2 poison damage for 3 turns"),
        Card("Ice Arrow", 3, "attack", 6, "Deal 6 damage + slow"),
        Card("Amulet", 2, "draw", 2, "Draw 2 cards"),
        Card("Curse", 4, "weaken", 50, "Reduce enemy damage by 50% for 2 turns"),
        Card("Fireball", 3, "burn", 5, "Deal 5 damage + burn for 1 turn"),
        Card("Mana Surge", 2, "mana", 3, "Increase max mana by 3"),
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
        Card("Beast Claw", 2, "attack", 6, "Deal 6 damage"),
        Card("Hard Shell", 1, "defend", 4, "Gain 4 armor"),
        Card("Regenerate", 3, "heal", 5, "Restore 5 HP"),
        Card("Fire Breath", 4, "burn", 4, "Deal 4 damage + burn for 2 turns"),
        Card("Rage", 3, "attack_all", 5, "Deal 5 damage to all"),
        Card("Rend", 3, "attack", 8, "Deal 8 damage"),
        Card("Stone Wall", 2, "defend", 5, "Gain 5 armor"),
        Card("Rejuvenation", 4, "heal", 7, "Restore 7 HP"),
        Card("Dark Lightning", 5, "attack", 12, "Deal 12 damage"),
        Card("Snake Venom", 3, "poison", 3, "Deal 3 poison damage for 3 turns"),
        Card("Frost Claw", 3, "attack", 7, "Deal 7 damage + slow"),
        Card("Dark Curse", 4, "weaken", 40, "Reduce enemy damage by 40% for 2 turns"),
        Card("Inferno", 3, "burn", 6, "Deal 6 damage + burn for 1 turn"),
        Card("Strength Surge", 2, "mana", 2, "Increase max mana by 2"),
        Card("Roar", 2, "draw", 2, "Draw 2 cards"),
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