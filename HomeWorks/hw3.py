from abc import ABC, abstractmethod

class Hero(ABC):
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.__health = health
        self.strength = strength

    def greet(self):
        print(f'Привет, я {self.name}, мой уровень {self.level}')

    def rest(self):
        print(f"{self.name} отдыхает")
        self.__health += 1

    @abstractmethod
    def attack(self):
        pass

class Warrior(Hero):
    def attack(self):
        print(f"{self.name} атакует мечом")

class Mage(Hero):
    def attack(self):
        print(f"{self.name} использует магию")

class Assassin(Hero):
    def attack(self):
        print(f"{self.name} атакует из-под тишка")

w = Warrior("Воин", 1, 100, 1)
m = Mage("Маг", 2, 100, 1)
a = Assassin("Ассасин", 3, 100, 1)

w.greet()
w.attack()
w.rest()
m.greet()
m.attack()
m.rest()
a.greet()
a.attack()
a.rest()
