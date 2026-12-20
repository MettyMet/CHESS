import pygame

from .squares import FILES, Square


BOARD_DIMENSION = 8
LIGHT_SQUARE = (240, 217, 181)
DARK_SQUARE = (181, 136, 99)


def board_rect(surface: pygame.Surface) -> pygame.Rect:
    width, height = surface.get_size()
    tile_size = min(width, height) // BOARD_DIMENSION

    if tile_size == 0:
        raise ValueError("Surface must be at least 8 pixels wide and high.")

    board_size = tile_size * BOARD_DIMENSION
    return pygame.Rect(
        (width - board_size) // 2,
        (height - board_size) // 2,
        board_size,
        board_size,
    )


def draw_board(surface: pygame.Surface) -> None:
    rect = board_rect(surface)
    tile_size = rect.width // BOARD_DIMENSION

    for row in range(BOARD_DIMENSION):
        for column in range(BOARD_DIMENSION):
            color = LIGHT_SQUARE if (row + column) % 2 == 0 else DARK_SQUARE
            square_rect = pygame.Rect(
                rect.x + column * tile_size,
                rect.y + row * tile_size,
                tile_size,
                tile_size,
            )
            pygame.draw.rect(surface, color, square_rect)


def square_rect(surface: pygame.Surface, square: Square) -> pygame.Rect:
    rect = board_rect(surface)
    tile_size = rect.width // BOARD_DIMENSION
    column = FILES.index(square.file)
    row = BOARD_DIMENSION - square.rank
    return pygame.Rect(
        rect.x + column * tile_size,
        rect.y + row * tile_size,
        tile_size,
        tile_size,
    )


def square_at(surface: pygame.Surface, position: tuple[int, int]) -> Square | None:
    rect = board_rect(surface)
    if not rect.collidepoint(position):
        return None

    tile_size = rect.width // BOARD_DIMENSION
    column = (position[0] - rect.x) // tile_size
    row = (position[1] - rect.y) // tile_size
    return Square(FILES[column], BOARD_DIMENSION - row)
