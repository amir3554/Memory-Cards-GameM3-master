"""Plantilla con las funciones que el alumnado debe completar para M3.

La capa gráfica llama a estas funciones para mover el estado del juego. No es
necesario crear clases; basta con manipular listas, diccionarios y tuplas.
"""
from __future__ import annotations

import random
from typing import Dict, List, Tuple

STATE_HIDDEN = "hidden"
STATE_VISIBLE = "visible"
STATE_FOUND = "found"

Card = Dict[str, str|tuple[int,int]]
Board = List[List[Card]]
Position = Tuple[int, int]
GameState = Dict[str, object]


def build_symbol_pool(rows: int, cols: int) -> List[str]:
    """Crea la lista de símbolos necesaria para rellenar todo el tablero.

    Sugerencia: parte de un listado básico de caracteres y duplícalo tantas
    veces como parejas necesites. Después baraja el resultado.
    """
    symbol_list_all = ["@", "#", "()", "!", "%", "*", "$", "&", "!", "+", "=", "?",
                "/", "^", "~", "<>", "{}", "[]", "O-)", ";-)", ":-D", ": 3", "OwO"]
    random.shuffle(symbol_list_all)
    total_pairs = (rows * cols) // 2
    symbols_needed = symbol_list_all[:total_pairs]
    symbol_list = symbols_needed * 2

    random.shuffle(symbol_list)

    return symbol_list


def create_game(rows: int, cols: int) -> GameState:
    """Genera el diccionario con el estado inicial del juego.

    El estado debe incluir:
    - ``board``: lista de listas con cartas (cada carta es un dict con
      ``symbol`` y ``state``).
    - ``pending``: lista de posiciones descubiertas en el turno actual.
    - ``moves``: contador de movimientos realizados.
    - ``matches``: parejas acertadas.
    - ``total_pairs``: número total de parejas disponibles.
    - ``rows`` / ``cols``: dimensiones del tablero.
    """
    total_pairs = (rows * cols) // 2
    symbols = build_symbol_pool(rows, cols)
    board: Board = []
    index = 0
    for r in range(rows):
        row: List[Card] = []
        for c in range(cols):
            if len(symbols) <= index:
                index = 0
            card: Card = {
                "symbol": symbols[index],
                "state": STATE_HIDDEN,
                'pos':(r, c)
            }
            row.append(card)
            index += 1
        board.append(row)
    game: GameState = {
        "board": board,
        "pending": [],
        "moves": 0,
        "matches": 0,
        "total_pairs": total_pairs,
        "rows": rows,
        "cols": cols,

    }
    return game


def reveal_card(game: GameState, row: int, col: int) -> bool:
    """Intenta descubrir la carta ubicada en ``row``, ``col``.

    Debe devolver ``True`` si el estado ha cambiado (es decir, la carta estaba
    oculta y ahora está visible) y ``False`` en cualquier otro caso. No permitas
    dar la vuelta a más de dos cartas simultáneamente.
    """
    pending = game["pending"]
    board = game["board"]
    card = board[row][col] # type: ignore
    if card["state"] == STATE_FOUND:
        return False
    card["state"] = STATE_VISIBLE

    if len(pending) >= 2: # type: ignore
        return False
    
    if card["state"] == STATE_HIDDEN:
        card["state"] = STATE_VISIBLE
    
    pending.append((row, col)) # type: ignore
    
    return True


def resolve_pending(game: GameState) -> Tuple[bool, bool]:
    
    """Resuelve el turno si hay dos cartas pendientes.

    Devuelve una tupla ``(resuelto, pareja_encontrada)``. Este método debe
    ocultar las cartas si son diferentes o marcarlas como ``found`` cuando
    coincidan. Además, incrementa ``moves`` y ``matches`` según corresponda.
    """
    pending = game["pending"]
    board = game["board"]
    moves = game["moves"]
    pos1 = pending[0] # type: ignore
    pos2 = pending[1] # type: ignore
    card1 = board[pos1[0]][pos1[1]] # type: ignore
    card2 = board[pos2[0]][pos2[1]] # type: ignore

    moves += 1 if card1['pos'] != card2['pos'] else 0# type: ignore
    
    if card1["state"] == STATE_FOUND or card2["state"] == STATE_FOUND:
        return (False, False)

    if card1["symbol"] == card2["symbol"] and  card1['pos'] != card2['pos']:
        card1["state"] = STATE_FOUND
        card2["state"] = STATE_FOUND
        game["moves"] = moves
        game["matches"] += 1 # type: ignore
        game["pending"] = []
        return (True, True)
    else:
        card1["state"] = STATE_HIDDEN
        card2["state"] = STATE_HIDDEN
        game["moves"] = moves
        game["pending"] = []
        return (True, False)

def has_won(game: GameState) -> bool:
    """Indica si se han encontrado todas las parejas."""
    if game["matches"] == game["total_pairs"]:
        return True
    return False
