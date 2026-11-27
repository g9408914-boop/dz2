from heroes import Hero
from enemies import Enemy, ENEMY_DATA

hero = Hero(name="Артур", health=150, damage=25, armor=4)
defeated_count = 0

print(f"🏟️ АРЕНА ПОЧИНАЄТЬСЯ! Герой: {hero.name} (HP: {hero.health})\n")

for data in ENEMY_DATA:
    enemy = Enemy(**data)
    print(f"--- На арену виходить: {enemy.name} [{enemy.difficulty}] (HP: {enemy.health}) ---")

    while hero.is_alive() and enemy.is_alive():
        hero.attack(enemy)
        if enemy.is_alive():
            enemy.attack(hero)

    if hero.is_alive():
        defeated_count += 1
        print(f"✅ {enemy.name} переможений! У героя залишилось {hero.health} HP.\n")
    else:
        print(f"\n💀 ПОРАЗКА! {hero.name} загинув у бою з ворогом {enemy.name}.")
        break

print("=== ПІДСУМОК АРЕНИ ===")
if hero.is_alive():
    print(f"🏆 Вітаємо! {hero.name} успішно пройшов усю арену!")
print(f"Переможено ворогів: {defeated_count} із {len(ENEMY_DATA)}")
