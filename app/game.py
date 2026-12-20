from dataclasses import dataclass, field

from .moves import in_check, king_square, legal_moves
from .pieces import Piece
from .rules import (
    Castling,
    castling_moves,
    fifty_move_draw,
    initial_castling_rights,
    update_castling_rights,
)
from .squares import FILES, Square, SquareColor


Occupant = tuple[Piece, SquareColor]
Position = dict[Square, Occupant]

BACK_RANK = (
    Piece.ROOK,
    Piece.KNIGHT,
    Piece.BISHOP,
    Piece.QUEEN,
    Piece.KING,
    Piece.BISHOP,
    Piece.KNIGHT,
    Piece.ROOK,
)


def initial_position() -> Position:
    position: Position = {}
    for file, piece in zip(FILES, BACK_RANK):
        position[Square(file, 1)] = (piece, SquareColor.WHITE)
        position[Square(file, 2)] = (Piece.PAWN, SquareColor.WHITE)
        position[Square(file, 7)] = (Piece.PAWN, SquareColor.BLACK)
        position[Square(file, 8)] = (piece, SquareColor.BLACK)
    return position


@dataclass
class Game:
    """Board state and turn handling; knows nothing about pygame."""

    position: Position
    turn: SquareColor = SquareColor.WHITE
    selected: Square | None = None
    destinations: set[Square] = field(default_factory=set)
    castling_rights: set[Square] = field(
        default_factory=initial_castling_rights
    )
    non_pawn_moves: int = 0
    draw: bool = False
    _castlings: dict[Square, Castling] = field(default_factory=dict)

    @classmethod
    def new(cls) -> "Game":
        return cls(position=initial_position())

    def click(self, square: Square | None) -> None:
        """Handle a click: move, select a piece of the turn or clear."""
        if self.draw:
            return
        if square is None:
            self.clear_selection()
        elif square in self.destinations:
            self._move(square)
        elif not self._select(square):
            self.clear_selection()

    def clear_selection(self) -> None:
        self.selected = None
        self.destinations = set()
        self._castlings = {}

    def checked_kings(self) -> set[Square]:
        """Squares of the kings that are currently threatened."""
        kings: set[Square] = set()
        for color in SquareColor:
            king = king_square(self.position, color)
            if king is not None and in_check(self.position, color):
                kings.add(king)
        return kings

    def _select(self, square: Square) -> bool:
        occupant = self.position.get(square)
        if occupant is None or occupant[1] is not self.turn:
            return False

        moves = legal_moves(self.position, square)
        self._castlings = {}
        if occupant[0] is Piece.KING:
            for castling in castling_moves(
                self.position, square, self.castling_rights
            ):
                moves.add(castling.king_to)
                self._castlings[castling.king_to] = castling

        self.selected = square
        self.destinations = moves
        return True

    def _move(self, destination: Square) -> None:
        if self.selected is None:
            return

        castling = self._castlings.get(destination)
        if castling is not None:
            origin = castling.king_from
            piece, color = self.position.pop(castling.king_from)
            rook = self.position.pop(castling.rook_from)
            self.position[castling.king_to] = (piece, color)
            self.position[castling.rook_to] = rook
        else:
            origin = self.selected
            piece, color = self.position.pop(origin)
            self.position[destination] = (piece, color)

        update_castling_rights(
            self.castling_rights, color, piece, origin, destination
        )
        if piece is Piece.PAWN:
            self.non_pawn_moves = 0
        else:
            self.non_pawn_moves += 1

        self.clear_selection()
        self.turn = self.turn.opponent
        if fifty_move_draw(self.non_pawn_moves):
            self.draw = True
