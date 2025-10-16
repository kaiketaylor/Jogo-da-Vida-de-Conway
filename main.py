# main.py
import os, sys, json, time
import pygame

from config import (WINDOW_WIDTH, WINDOW_HEIGHT, CELL_SIZE, GRID_WIDTH, GRID_HEIGHT,
                    FPS, TOROIDAL, BG_COLOR, GRID_COLOR, YOUNG_COLOR, OLD_COLOR,
                    SHOW_GRID, SHOW_HELP, RANDOM_P, ZOOM_MIN, ZOOM_MAX, ZOOM_STEP,
                    SAVE_DIR, PATTERN_DIR)

from life.core import Grid
from life.renderer import Renderer, Camera
from life.patterns import list_available_patterns, get_pattern
from life.ui import HELP_TEXT, compose_status_lines

def clamp(v, lo, hi): return max(lo, min(hi, v))

def ensure_dirs():
    os.makedirs(SAVE_DIR, exist_ok=True)
    os.makedirs(PATTERN_DIR, exist_ok=True)

def save_state(grid: Grid) -> str:
    ts = time.strftime("%Y%m%d-%H%M%S")
    path = os.path.join(SAVE_DIR, f"life_{ts}.json")
    grid.save_json(path)
    return path

def load_last_state() -> Grid | None:
    if not os.path.isdir(SAVE_DIR):
        return None
    files = [f for f in os.listdir(SAVE_DIR) if f.endswith(".json")]
    if not files:
        return None
    files.sort(reverse=True)
    path = os.path.join(SAVE_DIR, files[0])
    try:
        return Grid.load_json(path)
    except Exception:
        return None

def main():
    ensure_dirs()
    pygame.init()
    pygame.display.set_caption("Jogo da Vida de Conway — Python")
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.RESIZABLE)
    clock = pygame.time.Clock()

    grid = Grid(GRID_WIDTH, GRID_HEIGHT, TOROIDAL)
    paused = False
    running = True
    target_fps = FPS
    random_p = RANDOM_P

    cam = Camera(CELL_SIZE, *screen.get_size())
    colors = {"bg": BG_COLOR, "grid": GRID_COLOR, "young": YOUNG_COLOR, "old": OLD_COLOR}
    renderer = Renderer(screen, cam, colors, show_grid=SHOW_GRID)

    patterns = list_available_patterns(PATTERN_DIR)
    pat_index = 0 if patterns else -1

    # Estado de entrada
    dragging_draw = False
    dragging_erase = False
    show_help = SHOW_HELP

    while running:
        # Eventos
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            elif e.type == pygame.VIDEORESIZE:
                screen = pygame.display.set_mode((e.w, e.h), pygame.RESIZABLE)
                renderer.screen = screen
                cam.win_w, cam.win_h = e.w, e.h

            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE:
                    paused = not paused
                elif e.key == pygame.K_n:
                    if paused:
                        grid.step()
                elif e.key == pygame.K_r:
                    grid.randomize(random_p)
                elif e.key == pygame.K_c:
                    grid.clear()
                elif e.key == pygame.K_g:
                    renderer.show_grid = not renderer.show_grid
                elif e.key == pygame.K_h:
                    show_help = not show_help
                elif e.key == pygame.K_s:
                    path = save_state(grid)
                    print(f"Salvo em: {path}")
                elif e.key == pygame.K_l:
                    g2 = load_last_state()
                    if g2:
                        grid = g2
                    else:
                        print("Nenhum save disponível.")
                elif e.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
                    target_fps = clamp(target_fps + 1, 1, 120)
                elif e.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    target_fps = clamp(target_fps - 1, 1, 120)
                elif e.key == pygame.K_LEFT:
                    cam.move(50, 0)
                elif e.key == pygame.K_RIGHT:
                    cam.move(-50, 0)
                elif e.key == pygame.K_UP:
                    cam.move(0, 50)
                elif e.key == pygame.K_DOWN:
                    cam.move(0, -50)
                elif e.key == pygame.K_LEFTBRACKET:   # [
                    if patterns:
                        pat_index = (pat_index - 1) % len(patterns)
                elif e.key == pygame.K_RIGHTBRACKET:  # ]
                    if patterns:
                        pat_index = (pat_index + 1) % len(patterns)
                elif e.key == pygame.K_p:
                    if patterns and pat_index >= 0:
                        mx, my = pygame.mouse.get_pos()
                        gx, gy = cam.screen_to_world(mx, my)
                        name = patterns[pat_index]
                        try:
                            pat = get_pattern(name, PATTERN_DIR)
                            grid.stamp_pattern(pat, gx, gy)
                        except Exception as ex:
                            print("Erro ao carregar padrão:", ex)
                elif pygame.K_1 <= e.key <= pygame.K_9:
                    # define probabilidade (0.1 .. 0.9)
                    random_p = (e.key - pygame.K_0) / 10.0

            elif e.type == pygame.MOUSEBUTTONDOWN:
                if e.button == 1:   # draw
                    dragging_draw = True
                    mx, my = e.pos
                    gx, gy = cam.screen_to_world(mx, my)
                    grid.set_alive(gx, gy, True)
                elif e.button == 3: # erase
                    dragging_erase = True
                    mx, my = e.pos
                    gx, gy = cam.screen_to_world(mx, my)
                    grid.set_alive(gx, gy, False)
                elif e.button == 4: # scroll up -> zoom in
                    cam.cell = clamp(cam.cell + ZOOM_STEP, ZOOM_MIN, ZOOM_MAX)
                elif e.button == 5: # scroll down -> zoom out
                    cam.cell = clamp(cam.cell - ZOOM_STEP, ZOOM_MIN, ZOOM_MAX)

            elif e.type == pygame.MOUSEBUTTONUP:
                if e.button == 1:
                    dragging_draw = False
                elif e.button == 3:
                    dragging_erase = False

            elif e.type == pygame.MOUSEMOTION:
                if dragging_draw or dragging_erase:
                    mx, my = e.pos
                    gx, gy = cam.screen_to_world(mx, my)
                    if dragging_draw:
                        grid.set_alive(gx, gy, True)
                    else:
                        grid.set_alive(gx, gy, False)

        # Simulação
        if not paused:
            grid.step()

        # Renderização
        renderer.draw(grid)

        # UI overlay
        status = compose_status_lines(grid.generation, target_fps, paused, random_p,
                                      patterns[pat_index] if patterns else "",
                                      cam.cell, (cam.offx, cam.offy), (grid.w, grid.h))
        if show_help:
            lines = status + [""] + ["Ajuda (H para esconder):"] + HELP_TEXT
        else:
            lines = status
        renderer.draw_overlay(lines, topleft=(8, 8))

        pygame.display.flip()
        clock.tick(target_fps)

    pygame.quit()

if __name__ == "__main__":
    main()
