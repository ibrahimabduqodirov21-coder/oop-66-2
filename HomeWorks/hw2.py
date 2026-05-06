class Hero:

    def __init__(self, name, lvl, health, strength):
        self.name = name
        self.lvl = lvl
        self.health = health
        self.strength = strength

    def greet(self):
        print(f"{self.name} Приветствую!")

    def attack(self):
        print(f"{self.name} наносит удар")

    def rest(self):
        print(f"{self.name} отдыхает")
        self.health += 1

class Warrior(Hero):
    def __init__(self, name, lvl, health, strength, stamina):
        super().__init__(name, lvl, health, strength)
        self.stamina = stamina

    def attack(self):
        print(f"{self.name} атакует мечом!")

class Mage(Hero):
    def __init__(self, name, lvl, health, strength, mana):
        super().__init__(name, lvl, health, strength)
        self.mana = mana

    def attack(self):
        print(f"{self.name} кастует заклинание!")

class Assassin(Hero):
    def __init__(self, name, lvl, health, strength, stealth):
        super().__init__(name, lvl, health, strength)
        self.stealth = stealth

    def attack(self):
        print(f"{self.name} атакует из-под тишка!")

w = Warrior("Warrior", 1, 100, 10, 10)
m = Mage("Mage", 2, 120, 12, 12)
a = Assassin("Assassin", 3, 130, 13, 13)

# w.greet()
# w.attack()
# m.greet()
# m.attack()
# a.greet()
# a.attack()

choice = input("Выберите героя: Warrior / Mage / Assassin ").lower()

if choice == "warrior":
    user = w
    enemy = m      # Маг бьет Воина (Бумага > Камень)
elif choice == "mage":
    user = m
    enemy = a      # Ассасин бьет Мага (Ножницы > Бумага)
elif choice == "assassin":
    user = a
    enemy = w      # Воин бьет Ассасина (Камень > Ножницы)
else:
    print("Неверный выбор!")
    exit()

print(f"\nВы выбрали: {user.name}")
print(f"Противник: {enemy.name}\n")

# Логика победы
if (user.name == "Warrior" and enemy.name == "Assassin"):
    print("Warrior победил!")
elif (user.name == "Assassin" and enemy.name == "Mage"):
    print("Assassin победил!")
elif (user.name == "Mage" and enemy.name == "Warrior"):
    print("Mage победил!")
elif user.name == enemy.name:
    print("Ничья!")
else:
    print(f"{enemy.name} победил!")