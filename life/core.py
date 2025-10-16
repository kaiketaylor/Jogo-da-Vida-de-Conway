# life/core.py
"""
Núcleo da simulação do Jogo da Vida (sem pygame).
Grade finita com opção toroidal. Armazena estado e idade das células.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import List, Tuple, Iterable
import json
import os

@dataclass
class Cell:
    """Representa uma célula com estado e idade."""
    alive: bool = False
    age: int = 0      # idade em gerações consecutivas vivas

class Grid:
    """
    Grade 2D de células. Fornece atualização por gerações segundo as regras de Conway.
    """
    def __init__(self, width: int, height: int, toroidal: bool = False):
        self.w = width
        self.h = height
        self.toroidal = toroidal
        self.cells: List[List[Cell]] = [[Cell() for _ in range(self.w)] for _ in range(self.h)]
        self.generation = 0

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.w and 0 <= y < self.h

    def get(self, x: int, y: int) -> Cell:
        return self.cells[y][x]

    def set_alive(self, x: int, y: int, alive: bool = True) -> None:
        if self.in_bounds(x, y):
            c = self.cells[y][x]
            if alive and not c.alive:
                c.alive = True
                c.age = 1
            elif alive and c.alive:
                # manter idade quando acionado novamente
                c.age = max(1, c.age)
            else:
                c.alive = False
                c.age = 0

    def toggle(self, x: int, y: int) -> None:
        if not self.in_bounds(x, y):
            return
        c = self.cells[y][x]
        if c.alive:
            c.alive = False
            c.age = 0
        else:
            c.alive = True
            c.age = 1

    def clear(self) -> None:
        for row in self.cells:
            for c in row:
                c.alive = False
                c.age = 0
        self.generation = 0

    def randomize(self, p: float) -> None:
        import random
        for y in range(self.h):
            for x in range(self.w):
                alive = random.random() < p
                c = self.cells[y][x]
                c.alive = alive
                c.age = 1 if alive else 0
        self.generation = 0

    def neighbors(self, x: int, y: int) -> int:
        """Conta vizinhos vivos 8-conectados."""
        cnt = 0
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                if self.toroidal:
                    nx %= self.w
                    ny %= self.h
                    if self.cells[ny][nx].alive:
                        cnt += 1
                else:
                    if 0 <= nx < self.w and 0 <= ny < self.h and self.cells[ny][nx].alive:
                        cnt += 1
        return cnt

    def step(self) -> None:
        """Avança uma geração segundo as regras de Conway."""
        to_live: List[Tuple[int, int]] = []
        to_die: List[Tuple[int, int]] = []
        for y in range(self.h):
            for x in range(self.w):
                c = self.cells[y][x]
                n = self.neighbors(x, y)
                if c.alive:
                    if n < 2 or n > 3:
                        to_die.append((x, y))
                    else:
                        # sobrevive
                        pass
                else:
                    if n == 3:
                        to_live.append((x, y))
        # aplica mudanças
        for (x, y) in to_die:
            self.cells[y][x].alive = False
            self.cells[y][x].age = 0
        for (x, y) in to_live:
            if not self.cells[y][x].alive:
                self.cells[y][x].alive = True
                self.cells[y][x].age = 1
        # incrementa idade das vivas
        for y in range(self.h):
            for x in range(self.w):
                c = self.cells[y][x]
                if c.alive:
                    c.age = min(c.age + 1, 255)  # limite para visual
        self.generation += 1

    def stamp_pattern(self, pattern: Iterable[Tuple[int,int]], origin_x: int, origin_y: int) -> None:
        """Carimba um padrão (lista de offsets x,y) na posição dada."""
        for px, py in pattern:
            x = origin_x + px
            y = origin_y + py
            if self.in_bounds(x, y):
                self.set_alive(x, y, True)

    # ---- Persistência simples (JSON) ----

    def to_dict(self) -> dict:
        alive_coords = [(x, y) for y in range(self.h) for x in range(self.w) if self.cells[y][x].alive]
        ages = {f"{x},{y}": self.cells[y][x].age for (x, y) in alive_coords}
        return {
            "w": self.w, "h": self.h,
            "toroidal": self.toroidal,
            "generation": self.generation,
            "alive": alive_coords,
            "ages": ages,
        }

    @staticmethod
    def from_dict(data: dict) -> "Grid":
        g = Grid(data["w"], data["h"], data.get("toroidal", False))
        g.generation = data.get("generation", 0)
        alive = data.get("alive", [])
        ages = data.get("ages", {})
        for (x, y) in alive:
            g.set_alive(x, y, True)
            a = int(ages.get(f"{x},{y}", 1))
            g.cells[y][x].age = max(1, min(a, 255))
        return g

    def save_json(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f)

    @staticmethod
    def load_json(path: str) -> "Grid":
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return Grid.from_dict(data)
