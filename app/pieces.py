from collections.abc import Mapping
from enum import Enum
from functools import lru_cache

import pygame

from .board import square_rect
from .squares import Square, SquareColor


class Piece(Enum):
    PAWN = "P"
    BISHOP = "A"
    KNIGHT = "C"
    QUEEN = "D"
    KING = "R"
    ROOK = "T"


PIECE_COLORS = {
    SquareColor.WHITE: (245, 245, 245),
    SquareColor.BLACK: (20, 20, 20),
}

OUTLINE_COLORS = {
    SquareColor.WHITE: (20, 20, 20),
    SquareColor.BLACK: (245, 245, 245),
}

OUTLINE_OFFSETS = (
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1),
    (-1, -1),
    (1, 1),
    (-1, 1),
    (1, -1),
)


@lru_cache(maxsize=None)
def _font(size: int) -> pygame.font.Font:
    return pygame.font.Font(None, size)


def draw_piece(
    surface: pygame.Surface,
    square: Square,
    piece: Piece,
    color: SquareColor,
) -> None:
    rect = square_rect(surface, square)
    font = _font(int(rect.height * 0.7))
    letter = font.render(piece.value, True, PIECE_COLORS[color])
    outline = font.render(piece.value, True, OUTLINE_COLORS[color])
    position = letter.get_rect(center=rect.center)

    for offset in OUTLINE_OFFSETS:
        surface.blit(outline, position.move(offset))
    surface.blit(letter, position)


def draw_pieces(
    surface: pygame.Surface,
    position: Mapping[Square, tuple[Piece, SquareColor]],
) -> None:
    """Draw every piece of `position` (square -> (piece, color)).

    This module only paints them and knows nothing about chess rules.
    """
    for square, (piece, color) in position.items():
        draw_piece(surface, square, piece, color)
