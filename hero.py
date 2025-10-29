import random
from entity import Entity
from map import Map

class Hero(Entity):
    """The player character; tracks position and handles movement/attacks."""
    def __init__(self, name: str):
        """Start me at (0, 0) with 25 HP and a dream."""
        super().__init__(name, 25)
        self._row = 0
        self._col = 0

    @property
    def location(self):
        """Return where I am on the map as (row, col)."""
        return (self._row, self._col)

    def attack(self, entity: Entity) -> str:
        """Hit for 2–5 damage and tell the story."""
        dmg = random.randint(2, 5)
        entity.take_damage(dmg)
        return f"{self.name} attacks a {entity.name} for {dmg} damage."

    # Movement helpers
    def go_north(self):
        """Try to move up one tile and report what’s there or 'o'."""
        return self._move(-1, 0)

    def go_south(self):
        """Try to move down one tile and report what’s there or 'o'."""
        return self._move(1, 0)

    def go_east(self):
        """Try to move right one tile and report what’s there or 'o'."""
        return self._move(0, 1)

    def go_west(self):
        """Try to move left one tile and report what’s there or 'o'."""
        return self._move(0, -1)

    def _move(self, dr: int, dc: int):
        """Core move helper: update my coords if in-bounds, else say 'o'."""
        m = Map()
        r2 = self._row + dr
        c2 = self._col + dc
        # in-bounds check
        if 0 <= r2 < len(m) and 0 <= c2 < len(m[r2]):
            self._row, self._col = r2, c2
            return m[r2][c2]
        return 'o'  # out of bounds
