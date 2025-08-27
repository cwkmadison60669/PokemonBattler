class Move:
    def __init__(self, basePower, element, name, pokeType):
        self.basePower = basePower
        self.element = element
        self.name = name
        self.STAB = 1.5 if self.element == pokeType else 1.0

class Tackle(Move):
    def __init__(self, pokeType):
        super().__init__(50, "Normal", "Tackle", pokeType)

class Scratch(Move):
    def __init__(self, pokeType):
        super().__init__(40, "Normal", "Scratch", pokeType)

class VineWhip(Move):
    def __init__(self, pokeType):
        super(). __init__(45, "grass", "VineWhip", pokeType)

class Ember(Move):
    def __init__(self, pokeType):
        super(). __init__(40, "fire", "Ember", pokeType)

class WaterGun(Move):
    def __init__(self, pokeType): 
        super(). __init__(40, "Water", "WaterGun", pokeType) 