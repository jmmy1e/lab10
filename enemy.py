import random
from entity import Entity

class Enemy(Entity):
    """A basic monster with a random name and hp, small attack values."""
    _NAMES = ["Goblin", "Vampire", "Ghoul", "Skeleton", "Zombie"]

    def __init__(self):
        """Pick a random name and HP, then build the enemy."""
        name = random.choice(Enemy._NAMES)
        hp = random.randint(4, 8)
        super().__init__(name, hp)

    def attack(self, entity: Entity) -> str:
        """Swing for 1–4 damage and say what I did."""
        dmg = random.randint(1, 4)
        entity.take_damage(dmg)
        return f"{self.name} attacks a {entity.name} for {dmg} damage."
