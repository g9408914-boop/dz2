class Hero:
    def __init__(self, name, health, damage, armor=0):
        self.name = name
        self.health = health
        self.damage = damage
        self.armor = armor

    def is_alive(self):
        return self.health > 0

    def take_damage(self, incoming_damage):
        actual_damage = max(1, incoming_damage - self.armor)
        self.health = max(0, self.health - actual_damage)
        return actual_damage

    def attack(self, enemy):
        dealt = enemy.take_damage(self.damage)
        print(f"⚔️ {self.name} атакує {enemy.name} і завдає {dealt} шкоди! (HP ворога: {enemy.health})")
