from dataclasses import dataclass
from enum import Enum


FILES = tuple("ABCDEFGH")
RANKS = tuple(range(1, 9))


class SquareColor(Enum):
    BLACK = "black"
    WHITE = "white"

    @property
    def opponent(self) -> "SquareColor":
        if self is SquareColor.WHITE:
            return SquareColor.BLACK
        return SquareColor.WHITE


@dataclass(frozen=True, slots=True)
class Square:
    file: str
    rank: int

    def __post_init__(self) -> None:
        if not isinstance(self.file, str) or self.file not in FILES:
            raise ValueError(f"Invalid file: {self.file}")
        if (
            not isinstance(self.rank, int)
            or isinstance(self.rank, bool)
            or self.rank not in RANKS
        ):
            raise ValueError(f"Invalid rank: {self.rank}")

    @property
    def notation(self) -> str:
        return f"{self.file}{self.rank}"

    @property
    def color(self) -> SquareColor:
        file_index = FILES.index(self.file)
        if (file_index + self.rank) % 2 == 1:
            return SquareColor.BLACK
        return SquareColor.WHITE


def create_squares() -> dict[str, Square]:
    squares: dict[str, Square] = {}
    for rank in RANKS:
        for file in FILES:
            square = Square(file, rank)
            squares[square.notation] = square
    return squares
