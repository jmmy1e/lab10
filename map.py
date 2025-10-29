# Singleton Map
# Reads / stores the dungeon layout and which cells are revealed.
class Map:
    """Singleton shared dungeon map with fog-of-war."""
    _instance = None
    _initialized = False

    def __new__(cls):
        """Always hand back the one and only Map instance."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """Load the grid from file once and set up the revealed flags."""
        if not Map._initialized:
            self._map = []
            with open("map.txt", "r") as f:
                for line in f:
                    row = [ch for ch in line.strip() if not ch.isspace()]
                    if row:
                        self._map.append(row)

            self._revealed = [[False for _ in row] for row in self._map]
            Map._initialized = True

    def __getitem__(self, row):
        """Let me index into the map like a list (m[row][col])."""
        return self._map[row]

    def __len__(self):
        """Return how many rows the map has."""
        return len(self._map)

    def show_map(self, loc: tuple[int, int]) -> str:
        """Return a grid string using 'x' for hidden fog and '*' for hero."""
        r, c = loc
        out_lines = []
        for i, row in enumerate(self._map):
            line_chars = []
            for j, ch in enumerate(row):
                if (i, j) == (r, c):
                    line_chars.append('*')
                elif self._revealed[i][j]:
                    line_chars.append(ch)
                else:
                    line_chars.append('x')
            out_lines.append(' '.join(line_chars))
        return "\n".join(out_lines)

    def reveal(self, loc: tuple[int, int]) -> None:
        """Mark this tile as seen so it shows up next time."""
        r, c = loc
        if 0 <= r < len(self._revealed) and 0 <= c < len(self._revealed[r]):
            self._revealed[r][c] = True

    def remove_at_loc(self, loc: tuple[int, int]) -> None:
        """Clear the tile at this spot and turn it into plain 'n'."""
        r, c = loc
        if 0 <= r < len(self._map) and 0 <= c < len(self._map[r]):
            self._map[r][c] = 'n'
