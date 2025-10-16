# life/patterns.py
"""
Padrões clássicos do Game of Life.
Formato interno: dicionário nome -> lista de (x,y) offsets.
Os arquivos em `patterns/*.life` usam o mesmo conceito (texto simples).
"""
from __future__ import annotations
from typing import Dict, List, Tuple
import os

BUILTIN_PATTERNS: Dict[str, List[Tuple[int,int]]] = {
    "glider": [
        (1,0), (2,1), (0,2), (1,2), (2,2)
    ],
    "lwss": [  # Lightweight spaceship
        (1,0),(2,0),(3,0),(4,0),
        (0,1),(4,1),
        (4,2),
        (0,3),(3,3)
    ],
    "pulsar": [
        (-6,-4),(-5,-4),(-4,-4),(-2,-4),(-1,-4),(0,-4),
        (-6,-9),(-5,-9),(-4,-9),(-2,-9),(-1,-9),(0,-9),
        (2,-4),(3,-4),(4,-4),(6,-4),(7,-4),(8,-4),
        (2,-9),(3,-9),(4,-9),(6,-9),(7,-9),(8,-9),
        (-6,-6),(-9,-6),(-3,-6),(1,-6),(4,-6),(7,-6),
        (-6,-7),(-9,-7),(-3,-7),(1,-7),(4,-7),(7,-7),
        (-6,-11),(-9,-11),(-3,-11),(1,-11),(4,-11),(7,-11),
        (-6,-12),(-9,-12),(-3,-12),(1,-12),(4,-12),(7,-12),
    ],
    "gosper_gun": [
        (0,4),(1,4),(0,5),(1,5),
        (10,4),(10,5),(10,6),
        (11,3),(11,7),
        (12,2),(12,8),
        (13,2),(13,8),
        (14,5),
        (15,3),(15,7),
        (16,4),(16,5),(16,6),
        (17,5),
        (20,2),(20,3),(20,4),
        (21,2),(21,3),(21,4),
        (22,1),(22,5),
        (24,0),(24,1),(24,5),(24,6),
        (34,2),(34,3),
        (35,2),(35,3)
    ]
}

def load_pattern_file(path: str):
    """
    Carrega padrão a partir de arquivo .life (texto com pares x,y por linha).
    Linhas iniciando com # são comentários.
    """
    coords: List[Tuple[int,int]] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.replace(",", " ").split()
            if len(parts) >= 2:
                try:
                    x = int(parts[0]); y = int(parts[1])
                    coords.append((x, y))
                except ValueError:
                    pass
    return coords

def list_available_patterns(directory: str) -> List[str]:
    names = list(BUILTIN_PATTERNS.keys())
    if os.path.isdir(directory):
        for fn in os.listdir(directory):
            if fn.endswith(".life"):
                names.append(os.path.splitext(fn)[0])
    names = sorted(list(dict.fromkeys(names)))
    return names

def get_pattern(name: str, directory: str):
    name = name.lower()
    if name in BUILTIN_PATTERNS:
        return BUILTIN_PATTERNS[name]
    path = os.path.join(directory, f"{name}.life")
    if os.path.isfile(path):
        return load_pattern_file(path)
    raise KeyError(f"Padrão '{name}' não encontrado.")
