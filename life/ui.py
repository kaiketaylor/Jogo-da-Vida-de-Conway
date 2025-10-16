# life/ui.py
"""
Overlay de ajuda e informações.
"""
from __future__ import annotations
from typing import List

HELP_TEXT = [
    "Jogo da Vida de Conway — Controles",
    "Espaço: Pausa/Play    N: Avançar 1 geração (pausado)",
    "R: Randomizar         C: Limpar",
    "[ / ]: Selecionar padrão     P: Carimbar no mouse",
    "+ / -: Aumentar / Diminuir FPS",
    "G: Mostrar/Ocultar grade      H: Ajuda",
    "S: Salvar estado              L: Carregar último save",
    "Mouse Esq: Desenhar   Dir: Apagar   Scroll: Zoom",
    "Setas: Mover a câmera",
    "",
    "Dica: Edite config.py para ajustar grade e visuais.",
]

def compose_status_lines(gen: int, fps: int, paused: bool, p: float, pat_name: str,
                         cell_size: int, cam_off: tuple, dims: tuple) -> List[str]:
    return [
        f"Geração: {gen}   FPS: {fps}   Estado: {'PAUSADO' if paused else 'RODANDO'}",
        f"Random p: {p:.2f}   Padrão selecionado: {pat_name or '-'}",
        f"Célula(px): {cell_size}   Cam offset: ({cam_off[0]}, {cam_off[1]})   Grade: {dims[0]}x{dims[1]}",
    ]
