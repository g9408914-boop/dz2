class Enemy:
    def __init__(self, name, health, damage, armor=0, difficulty="Звичайний"):
        self.name = name
        self.health = health
        self.damage = damage
        self.armor = armor
        self.difficulty = difficulty

    def is_alive(self):
        return self.health > 0

    def take_damage(self, incoming_damage):
        actual_damage = max(1, incoming_damage - self.armor)
        self.health = max(0, self.health - actual_damage)
        return actual_damage

    def attack(self, hero):
        dealt = hero.take_damage(self.damage)
        print(f"🩸 {self.name} атакує {hero.name} і завдає {dealt} шкоди! (HP героя: {hero.health})")


ENEMY_DATA = [
    {"name": "Слизень", "health": 35, "damage": 8, "armor": 0, "difficulty": "Легкий"},
    {"name": "Скелет-воїн", "health": 60, "damage": 14, "armor": 3, "difficulty": "Середній"},
    {"name": "Темний лицар", "health": 90, "damage": 20, "armor": 5, "difficulty": "Складний"},
]
