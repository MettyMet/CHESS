import pygame


BOARD_DIMENSION = 8
LIGHT_SQUARE = (240, 217, 181)
DARK_SQUARE = (181, 136, 99)


def draw_board(surface: pygame.Surface) -> None:
    width, height = surface.get_size()
    tile_size = min(width, height) // BOARD_DIMENSION

    if tile_size == 0:
        raise ValueError("Surface must be at least 8 pixels wide and high.")

    board_size = tile_size * BOARD_DIMENSION
    offset_x = (width - board_size) // 2
    offset_y = (height - board_size) // 2

    for row in range(BOARD_DIMENSION):
        for column in range(BOARD_DIMENSION):
            color = LIGHT_SQUARE if (row + column) % 2 == 0 else DARK_SQUARE
            rect = pygame.Rect(
                offset_x + column * tile_size,
                offset_y + row * tile_size,
                tile_size,
                tile_size,
            )
            pygame.draw.rect(surface, color, rect)
