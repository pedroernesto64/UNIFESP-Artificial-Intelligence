import random
from enum import Enum, auto

class Elemts(Enum):
    PIT = auto()
    WUMPUS = auto()
    GOLD = auto()
    BREEZE = auto()
    STENCH = auto()


class Mundo:
    def __init__(self, tamanho):
        def sorteia():
            a, b = random.randint(0, tamanho-1), random.randint(0, tamanho-1)
            return a,b

        def coloca_marcador(mundo, x, y, marcador):
            if 0 <= x < tamanho and 0 <= y < tamanho:
                if marcador not in mundo[x][y]:
                    mundo[x][y].append(marcador)

        def geraMundo():
            mundo = [[[] for _ in range(tamanho)] for _ in range(tamanho)]
            proibidos = [(tamanho-1, 0), (tamanho-2, 0), (tamanho-1, 1)]

            i = 0
            while i < tamanho-1:
                a, b = sorteia()
                if not mundo[a][b] and (a, b) not in proibidos:
                    mundo[a][b].append(Elemts.PIT)
                    for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
                        coloca_marcador(mundo, a + dx, b + dy, Elemts.BREEZE)
                    i += 1

            wumpus_posicionado = False
            while not wumpus_posicionado:
                a, b = sorteia()
                if Elemts.PIT not in mundo[a][b] and (a, b) not in proibidos:
                    mundo[a][b].append(Elemts.WUMPUS)
                    for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
                        coloca_marcador(mundo, a + dx, b + dy, Elemts.STENCH)
                    wumpus_posicionado = True

            ouro_posicionado = False
            while not ouro_posicionado:
                a, b = sorteia()
                if Elemts.PIT not in mundo[a][b] and Elemts.WUMPUS not in mundo[a][b] and (a, b) not in proibidos:
                    mundo[a][b].append(Elemts.GOLD)
                    ouro_posicionado = True

            return mundo

        self.mundo = geraMundo()

    def visualizaMundo(self):
        mapping = {
            Elemts.PIT: "P",
            Elemts.WUMPUS: "W",
            Elemts.GOLD: "G",
            Elemts.BREEZE: "b",
            Elemts.STENCH: "s"
        }

        for row in self.mundo:
            row_display = []
            for cell in row:
                if not cell:
                    row_display.append("[  ]")
                else:
                    content = "".join([mapping.get(item, "?") for item in cell])
                    row_display.append(f"[{content:^2}]")
            print(" ".join(row_display))
