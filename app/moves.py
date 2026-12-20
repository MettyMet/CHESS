from collections.abc import Mapping

from .pieces import Piece
from .squares import FILES, RANKS, Square, SquareColor


Position = Mapping[Square, tuple[Piece, SquareColor]]

KNIGHT_OFFSETS = (
    (-2, -1),
    (-2, 1),
    (-1, -2),
    (-1, 2),
    (1, -2),
    (1, 2),
    (2, -1),
    (2, 1),
)

KING_OFFSETS = (
    (-1, -1),
    (-1, 0),
    (-1, 1),
    (0, -1),
    (0, 1),
    (1, -1),
    (1, 0),
    (1, 1),
)

BISHOP_DIRECTIONS = ((-1, -1), (-1, 1), (1, -1), (1, 1))
ROOK_DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def step(square: Square, file_offset: int, rank_offset: int) -> Square | None:
    column = FILES.index(square.file) + file_offset
    row = square.rank - 1 + rank_offset
    if 0 <= column < len(FILES) and 0 <= row < len(RANKS):
        return Square(FILES[column], row + 1)
    return None


def _is_own(position: Position, square: Square, color: SquareColor) -> bool:
    occupant = position.get(square)
    return occupant is not None and occupant[1] is color


def _is_enemy(position: Position, square: Square, color: SquareColor) -> bool:
    occupant = position.get(square)
    return occupant is not None and occupant[1] is not color


def _pawn_moves(position: Position, origin: Square, color: SquareColor) -> set[Square]:
    direction = 1 if color is SquareColor.WHITE else -1
    start_rank = 2 if color is SquareColor.WHITE else 7
    moves: set[Square] = set()

    ahead = step(origin, 0, direction)
    if ahead is not None and ahead not in position:
        moves.add(ahead)
        double = step(origin, 0, 2 * direction)
        if origin.rank == start_rank and double is not None and double not in position:
            moves.add(double)

    for file_offset in (-1, 1):
        capture = step(origin, file_offset, direction)
        if capture is not None and _is_enemy(position, capture, color):
            moves.add(capture)

    return moves


def _jump_moves(
    position: Position,
    origin: Square,
    color: SquareColor,
    offsets: tuple[tuple[int, int], ...],
) -> set[Square]:
    moves: set[Square] = set()
    for file_offset, rank_offset in offsets:
        square = step(origin, file_offset, rank_offset)
        if square is not None and not _is_own(position, square, color):
            moves.add(square)
    return moves


def _sliding_moves(
    position: Position,
    origin: Square,
    color: SquareColor,
    directions: tuple[tuple[int, int], ...],
) -> set[Square]:
    moves: set[Square] = set()
    for file_offset, rank_offset in directions:
        square = step(origin, file_offset, rank_offset)
        while square is not None:
            if _is_own(position, square, color):
                break
            moves.add(square)
            if square in position:
                break
            square = step(square, file_offset, rank_offset)
    return moves


def _has(
    position: Position,
    square: Square | None,
    piece: Piece,
    color: SquareColor,
) -> bool:
    if square is None:
        return False
    occupant = position.get(square)
    return occupant is not None and occupant[0] is piece and occupant[1] is color


def king_square(position: Position, color: SquareColor) -> Square | None:
    for square, (piece, piece_color) in position.items():
        if piece is Piece.KING and piece_color is color:
            return square
    return None


def is_attacked(position: Position, target: Square, by_color: SquareColor) -> bool:
    """Return True if a piece of `by_color` attacks `target` in `position`."""
    pawn_rank_offset = -1 if by_color is SquareColor.WHITE else 1
    for file_offset in (-1, 1):
        source = step(target, file_offset, pawn_rank_offset)
        if _has(position, source, Piece.PAWN, by_color):
            return True

    for file_offset, rank_offset in KNIGHT_OFFSETS:
        source = step(target, file_offset, rank_offset)
        if _has(position, source, Piece.KNIGHT, by_color):
            return True

    for file_offset, rank_offset in KING_OFFSETS:
        source = step(target, file_offset, rank_offset)
        if _has(position, source, Piece.KING, by_color):
            return True

    sliding_attackers = (
        (BISHOP_DIRECTIONS, (Piece.BISHOP, Piece.QUEEN)),
        (ROOK_DIRECTIONS, (Piece.ROOK, Piece.QUEEN)),
    )
    for directions, attackers in sliding_attackers:
        for file_offset, rank_offset in directions:
            square = step(target, file_offset, rank_offset)
            while square is not None:
                occupant = position.get(square)
                if occupant is not None:
                    if occupant[1] is by_color and occupant[0] in attackers:
                        return True
                    break
                square = step(square, file_offset, rank_offset)

    return False


def in_check(position: Position, color: SquareColor) -> bool:
    king = king_square(position, color)
    return king is not None and is_attacked(position, king, color.opponent)


def _pseudo_moves(position: Position, origin: Square) -> set[Square]:
    occupant = position.get(origin)
    if occupant is None:
        return set()

    piece, color = occupant
    if piece is Piece.PAWN:
        return _pawn_moves(position, origin, color)
    if piece is Piece.KNIGHT:
        return _jump_moves(position, origin, color, KNIGHT_OFFSETS)
    if piece is Piece.BISHOP:
        return _sliding_moves(position, origin, color, BISHOP_DIRECTIONS)
    if piece is Piece.ROOK:
        return _sliding_moves(position, origin, color, ROOK_DIRECTIONS)
    if piece is Piece.QUEEN:
        return _sliding_moves(
            position,
            origin,
            color,
            BISHOP_DIRECTIONS + ROOK_DIRECTIONS,
        )
    return _jump_moves(position, origin, color, KING_OFFSETS)


def legal_moves(position: Position, origin: Square) -> set[Square]:
    """Return the squares the piece at `origin` can legally move to.

    Own pieces block; enemy pieces can be captured. A move is only legal if
    it leaves the mover's king safe: it must capture or block the threat,
    or move the king out of check. Castling, en passant and promotion are
    not handled yet.
    """
    occupant = position.get(origin)
    if occupant is None:
        return set()

    color = occupant[1]
    moves: set[Square] = set()
    for destination in _pseudo_moves(position, origin):
        simulated = dict(position)
        simulated[destination] = simulated.pop(origin)
        if not in_check(simulated, color):
            moves.add(destination)
    return moves
