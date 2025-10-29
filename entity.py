from abc import ABC, abstractmethod

class Entity(ABC):
    """Simple game character with a name, hp, and basic actions."""
    def __init__(self, name: str, max_hp: int):
        """Set up the character’s name and starting HP."""
        self._name = name
        self._max_hp = max_hp
        self._hp = max_hp

    @property
    def name(self) -> str:
        """Return the character’s name."""
        return self._name

    @property
    def hp(self) -> int:
        """Return current HP."""
        return self._hp

    def take_damage(self, dmg: int) -> None:
        """Subtract damage from HP, flooring at 0 so we don’t go negative."""
        self._hp = max(0, self._hp - max(0, int(dmg)))

    def heal(self) -> None:
        """Restore hp to full."""
        self._hp = self._max_hp

    def __str__(self) -> str:
        """Two-line display with my name and HP bar-style numbers."""
        return f"{self._name}\nHP: {self._hp}/{self._max_hp}"

    @abstractmethod
    def attack(self, entity: "Entity") -> str:
        """Do damage to another entity and return a short message."""
        pass
