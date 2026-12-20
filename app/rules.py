"""Game rules that depend on move history.

Each public function is one rule:
- castling_moves: the king and a rook may castle when neither has moved
  and the squares between them are empty.
- fifty_move_draw: 50 moves of pieces that are not pawns end in a draw.
"""

from dataclasses import dataclass

from .moves import in_check, is_attacked, step
from .pieces import Piece
from .squares import FILES, Square, SquareColor


FIFTY_MOVE_LIMIT = 50

KING_HOMES = {
    SquareColor.WHITE: Square("E", 1),
    SquareColor.BLACK: Square("E", 8),
}

ROOK_HOMES = {
    SquareColor.WHITE: (Square("A", 1), Square("H", 1)),
    SquareColor.BLACK: (Square("A", 8), Square("H", 8)),
}


@dataclass(frozen=True, slots=True)
class Castling:
    king_from: Square
    king_to: Square
    rook_from: Square
    rook_to: Square


def initial_castling_rights() -> set[Square]:
    """Rook home squares whose rook has not moved yet."""
    return {home for homes in ROOK_HOMES.values() for home in homes}


def _between(origin: Square, target: Square, direction: int) -> list[Square]:
    squares: list[Square] = []
    square = step(origin, direction, 0)
    while square is not None and square != target:
        squares.append(square)
        square = step(square, direction, 0)
    return squares


def _leaves_king_safe(
    position: dict[Square, tuple[Piece, SquareColor]],
    castling: Castling,
    color: SquareColor,
) -> bool:
    simulated = dict(position)
    simulated[castling.king_to] = simulated.pop(castling.king_from)
    simulated[castling.rook_to] = simulated.pop(castling.rook_from)
    return not in_check(simulated, color)


def castling_moves(
    position: dict[Square, tuple[Piece, SquareColor]],
    king_origin: Square,
    castling_rights: set[Square],
) -> list[Castling]:
    """Rule 1: castling.

    The king and a rook may castle when the squares between them are empty,
    no enemy piece attacks any of those squares (its line of movement lies
    between the king and the rook), neither piece has moved (the rook home
    square is still in `castling_rights`) and the king is not left in check
    after the move. The king moves two squares toward the rook and the rook
    is placed next to the king.
    """
    occupant = position.get(king_origin)
    if occupant is None or occupant[0] is not Piece.KING:
        return []

    color = occupant[1]
    castlings: list[Castling] = []
    for rook_home in ROOK_HOMES[color]:
        if rook_home not in castling_rights:
            continue
        if position.get(rook_home) != (Piece.ROOK, color):
            continue

        direction = (
            1
            if FILES.index(rook_home.file) > FILES.index(king_origin.file)
            else -1
        )
        between = _between(king_origin, rook_home, direction)
        if any(position.get(square) is not None for square in between):
            continue
        if any(is_attacked(position, square, color.opponent) for square in between):
            continue

        king_to = step(king_origin, 2 * direction, 0)
        rook_to = step(king_origin, direction, 0)
        if king_to is None or rook_to is None:
            continue

        castling = Castling(king_origin, king_to, rook_home, rook_to)
        if not _leaves_king_safe(position, castling, color):
            continue
        castlings.append(castling)

    return castlings


def update_castling_rights(
    rights: set[Square],
    color: SquareColor,
    piece: Piece,
    origin: Square,
    destination: Square,
) -> None:
    """Lose castling rights once the king or rook moves or a home changes."""
    if piece is Piece.KING:
        rights.difference_update(ROOK_HOMES[color])
    elif piece is Piece.ROOK:
        rights.discard(origin)
    rights.discard(destination)


def fifty_move_draw(non_pawn_moves: int) -> bool:
    """Rule 2: the game is drawn after 50 moves of non-pawn pieces."""
    return non_pawn_moves >= FIFTY_MOVE_LIMIT
