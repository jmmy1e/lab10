"""
LAB #10
    10/29/2025
    Student 1: Jimmy Le
    Student 2: Daniel McCray

    Singleton Dungeon: The Map is a single shared instance.
    Explore the grid, fight enemies, use items, and reach the exit.
"""
import random
from hero import Hero
from enemy import Enemy
from map import Map
from check_input import get_int_range

def print_map_and_hero(h: Hero, m: Map):
    """Show my stats, reveal what I can see, and list my move options."""
    print(h)
    print(m.show_map(h.location))
    print()
    print("1. Go North")
    print("2. Go South")
    print("3. Go East")
    print("4. Go West")
    print("5. Quit")

def do_move(h: Hero, choice: int) -> str:
    """Take one step in the chosen direction and tell me what’s there or 'o'."""
    if choice == 1:
        return h.go_north()
    if choice == 2:
        return h.go_south()
    if choice == 3:
        return h.go_east()
    if choice == 4:
        return h.go_west()
    return 'o'

def run_away(h: Hero) -> None:
    """Panic move to a random valid tile, reveal it, and skip any encounter."""
    m = Map()
    dirs = [h.go_north, h.go_south, h.go_east, h.go_west]
    while True:
        tile = random.choice(dirs)()
        if tile != 'o':
            m.reveal(h.location)
            print("You ran away!")
            break

def main():
    """Run the dungeon loop until I escape, quit, or die trying."""
    name = input("What is your name, traveler? ")
    print()
    hero = Hero(name)
    m = Map()
    # Ensure start is revealed
    m.reveal(hero.location)

    # Main loop
    while True:
        print_map_and_hero(hero, m)
        choice = get_int_range("Enter choice: ", 1, 5)
        print()

        if choice == 5:
            print("Game Over")
            break

        tile = do_move(hero, choice)
        # Reveal new spot
        m.reveal(hero.location)

        # Encounters
        if tile == 'o':
            print("You cannot go that way...\n")
            continue
        elif tile == 'n':
            print("There is nothing here...\n")
        elif tile == 's':
            print("You wound up back at the start of the dungeon.\n")
        elif tile == 'i':
            print("You found a Health Potion! You drink it to restore your health.\n")
            hero.heal()
            m.remove_at_loc(hero.location)
        elif tile == 'm':
            enemy = Enemy()
            print(f"You encounter a {enemy.name}")
            print(f"HP: {enemy.hp}/{enemy._max_hp}")

            # Combat loop
            while enemy.hp > 0 and hero.hp > 0:
                print("1. Attack " + enemy.name)
                print("2. Run Away")
                fight_choice = get_int_range("Enter choice: ", 1, 2)
                if fight_choice == 2:
                    run_away(hero)
                    break
                # Attack
                print(hero.attack(enemy))
                if enemy.hp <= 0:
                    print(f"You have slain a {enemy.name}\n")
                    m.remove_at_loc(hero.location)
                    break
                # Enemy counter
                print(enemy.attack(hero))
                if hero.hp <= 0:
                    print(f"{hero.name} has fallen...\nGame Over")
                    return
        elif tile == 'f':
            print("Congratulations! You found the exit.\nGame Over")
            break

if __name__ == "__main__":
    main()