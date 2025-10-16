# life/renderer.py
"""
Renderização com pygame e interação básica (zoom, pan, desenho).
"""
from __future__ import annotations
from typing import Tuple
import pygame

def lerp_color(a: Tuple[int,int,int], b: Tuple[int,int,int], t: float) -> Tuple[int,int,int]:
    t = max(0.0, min(1.0, t))
    return (int(a[0] + (b[0]-a[0])*t),
            int(a[1] + (b[1]-a[1])*t),
            int(a[2] + (b[2]-a[2])*t))

class Camera:
    def __init__(self, cell_size: int, win_w: int, win_h: int):
        self.cell = cell_size
        self.offx = 0
        self.offy = 0
        self.win_w = win_w
        self.win_h = win_h

    def world_to_screen(self, x: int, y: int) -> Tuple[int,int]:
        return x * self.cell + self.offx, y * self.cell + self.offy

    def screen_to_world(self, sx: int, sy: int) -> Tuple[int,int]:
        wx = (sx - self.offx) // self.cell
        wy = (sy - self.offy) // self.cell
        return int(wx), int(wy)

    def move(self, dx_px: int, dy_px: int):
        self.offx += dx_px
        self.offy += dy_px

class Renderer:
    def __init__(self, screen, camera: Camera, colors, show_grid: bool = True):
        self.screen = screen
        self.cam = camera
        self.colors = colors
        self.show_grid = show_grid
        self.font = pygame.font.SysFont("consolas", 16)

    def draw(self, grid) -> None:
        self.screen.fill(self.colors["bg"])
        # células
        cell = self.cam.cell
        start_x = max(0, -self.cam.offx // cell - 1)
        start_y = max(0, -self.cam.offy // cell - 1)
        end_x = min(grid.w, (self.cam.win_w - self.cam.offx) // cell + 2)
        end_y = min(grid.h, (self.cam.win_h - self.cam.offy) // cell + 2)

        for y in range(start_y, end_y):
            for x in range(start_x, end_x):
                c = grid.cells[y][x]
                if not c.alive:
                    continue
                # cor pela idade (0..255) -> t (0..1)
                t = min(c.age / 20.0, 1.0)
                col = lerp_color(self.colors["young"], self.colors["old"], t)
                sx, sy = self.cam.world_to_screen(x, y)
                pygame.draw.rect(self.screen, col, (sx, sy, cell-1, cell-1))

        # grid
        if self.show_grid and cell >= 8:
            grid_color = self.colors["grid"]
            # linhas verticais
            vx0 = (start_x * cell) + self.cam.offx
            for x in range(start_x, end_x + 1):
                sx = x * cell + self.cam.offx
                pygame.draw.line(self.screen, grid_color, (sx, 0), (sx, self.cam.win_h), 1)
            # linhas horizontais
            for y in range(start_y, end_y + 1):
                sy = y * cell + self.cam.offy
                pygame.draw.line(self.screen, grid_color, (0, sy), (self.cam.win_w, sy), 1)

    def draw_overlay(self, text_lines, topleft=(8,8)) -> None:
        x, y = topleft
        for line in text_lines:
            surf = self.font.render(line, True, (230, 230, 235))
            self.screen.blit(surf, (x, y))
            y += self.font.get_height() + 2
