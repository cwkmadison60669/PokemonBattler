import random
from move import Tackle, VineWhip, Scratch, Ember, WaterGun

class Pokemon:
    def __init__(self, name, species, element, weakness, resistance, moveSet):
        self.health = random.randint(115, 150)
        self.attack = random.randint(80, 115)
        self.defense = random.randint(80, 115)
        self.speed = random.randint(80, 115)

        self.name = name
        self.species = species
        self.element = element
        self.moveSet = moveSet
        self.resistance = resistance
        self.weakness = weakness
    
    def calculateDamage(self, move, attackerAttack, attackerName):
        import random
        if move.element in self.weakness:
            typeEffect = 2.0
            print(f"{attackerName} used {move.name}... it's super effective!")
        elif move.element in self.resistance:
            typeEffect = 0.5
            print(f"{attackerName} used {move.name}... it's not very effective.")
        else:
            typeEffect: 1.0
            print(f"{attackerName} used {move.name}")

            base = ((0.44 * (attackerAttack / self.defense)) * move.basePower + 2)
            randMod = random.uniform(0.85, 1.0)
            crit = 2 if random.random() < 0.1 else 1
            modifier = move.STAB * typeEffect * crit * randMod
            damage = base * modifier
            self.health -= damage
            self.health = max(self.health, 0)


class Bulbasaur(Pokemon): 
    def __init__(self, name):
        super().__init__(name, "Bulbasaur", "Grass", "Fire", ["Water"], 
                         [Tackle("Grass"), VineWhip("Grass")] )
        
class Charmander(Pokemon):
    def __init__(self, name):
        super().__init__(name, "Charmander", ["Grass"], "Fire", "Water",
                         [Scratch("Fire"), Ember("Fire")])
        
class Squirtle(Pokemon):
    def __init__(self, name):
        super().__init__(name, "Squirtle", "Water", "Grass", ["Fire"],
                         [Tackle("Water"), WaterGun("Water")] )


