# Jogo da Vida de Conway — Python + Pygame

Um projeto completo, modular e didático do **Game of Life**, usando **apenas** Python 3.9+ e **pygame**.

## Requisitos
- Python 3.9+
- pygame `pip install pygame`

## Como executar
```bash
pip install pygame
python main.py
```
> Dica: Rode a partir da pasta do projeto.

## Controles
- **Espaço**: Pausar / Continuar
- **N**: Avançar 1 geração (quando pausado)
- **R**: Randomizar grade (probabilidade atual)
- **C**: Limpar grade
- **G**: Mostrar/ocultar grade
- **H**: Mostrar/ocultar ajuda
- **S**: Salvar estado atual (gera arquivo em `saves/`)
- **L**: Carregar último `save` (se existir)
- **[** e **]**: Selecionar padrão
- **P**: Carimbar padrão selecionado na posição do mouse
- **+** / **-**: Aumentar / diminuir FPS (velocidade de simulação)
- **1..9**: Definir probabilidade base p para randomizar (0.1 a 0.9)
- **Botão esquerdo**: Desenhar células vivas
- **Botão direito**: Apagar
- **Roda do mouse**: Zoom (escala de célula) 
- **Setas**: Mover a câmera quando a grade é maior que a janela

## Recursos
- Grade finita (com opção de contorno toroidal no `config.py`).
- Sistema de **idade** por célula (cores mais fortes para células antigas).
- **Zoom** e **pan** da câmera.
- **Editor** com desenho via mouse e carimbo de **padrões clássicos** (glider, pulsar, LWSS, Gosper glider gun etc.).
- **Salvamento/carregamento** simples em JSON.
- Renderização eficiente e limpa.

## Estrutura
```
game_of_life/
├── main.py
├── config.py
├── life/
│   ├── core.py
│   ├── renderer.py
│   ├── patterns.py
│   └── ui.py
├── patterns/
│   ├── glider.life
│   ├── pulsar.life
│   ├── lwss.life
│   └── gosper_gun.life
├── saves/
└── assets/
    └── icon.txt
```
> Os arquivos `.life` são listas de coordenadas relativas (x,y) em texto.

## Notas
- Sem bibliotecas externas além de `pygame`.
- Código com docstrings e comentários para estudos.
