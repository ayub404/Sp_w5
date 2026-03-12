from abc import ABC, abstractmethod

class Weapon:
    @abstractmethod
    def attack(self, target):
        pass

class SurvivalGear:
    @abstractmethod
    def use(self, user):
        pass


class Enemy:

    def __init__(self, name, health):
        self.name = name
        self.health = health


class M60MachineGun(Weapon):
    def attack(self, target):
        damage = 40
        target.health = max(0, target.health - damage)
        print(f"Rambo sprays bullets at {target.name}! (-40 HP)")
class Medkit(SurvivalGear):
    def use(self, user):
        
        print(f"Rambo bandages his wounds. (+50 HP)")
        user.health += 50
class ExplosiveArrow(Weapon,SurvivalGear):
    def attack(self, target):
        damage = 60
        target.health = target.health - damage
        print(f"Rambo fires an explosive arrow at {target.name}!! BOOM! (-60 HP)")
    def use(self, user):
        heal = 20
        user.health += 20
        print(f"Rambo uses the arrow powder to start a campfire. (+20 HP)")
    
class Rembo:
    health = 100
    inventory = []
    def pick_up(self, item):
        self.inventory.append(item)
    
    def engage(self, target):
        for item in self.inventory:
            if isinstance(item, Weapon):
                item.attack(target)
    def survive(self):
        for item in self.inventory:
            if isinstance(item, SurvivalGear):
                item.use(self)


rambo = Rembo()
enemy = Enemy("Sheriff Teasle", 100)

rambo.pick_up(M60MachineGun())
rambo.pick_up(Medkit())
rambo.pick_up(ExplosiveArrow())

rambo.engage(enemy)
print(f"Sheriff Teasle's Health: {enemy.health}")
print("---")
rambo.survive()
print(f"Rambo's Health: {rambo.health}")