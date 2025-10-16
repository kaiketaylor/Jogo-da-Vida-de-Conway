# config.py
"""
Configurações globais do Jogo da Vida.
Edite aqui para ajustar comportamento padrão.
"""

# Tamanho visível da janela (em pixels)
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700

# Tamanho da célula em pixels (escala inicial; pode mudar com zoom)
CELL_SIZE = 12

# Tamanho da grade (em células)
GRID_WIDTH = 120
GRID_HEIGHT = 90

# Simulação
FPS = 12                   # frames por segundo (velocidade base)
TOROIDAL = False           # True: bordas "enroladas" (mundo toroidal)

# Visual
BG_COLOR = (18, 18, 20)    # fundo
GRID_COLOR = (40, 40, 46)  # cor do traço da grade
YOUNG_COLOR = (120, 200, 255)  # cor base célula jovem
OLD_COLOR = (0, 255, 120)      # cor base célula antiga

# UI
SHOW_GRID = True
SHOW_HELP = True

# Editor
RANDOM_P = 0.20    # probabilidade padrão de célula viva ao randomizar
ZOOM_MIN = 5
ZOOM_MAX = 40
ZOOM_STEP = 1

# Salvamento
SAVE_DIR = "saves"
PATTERN_DIR = "patterns"
