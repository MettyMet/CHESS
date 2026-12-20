import pygame

from .board import square_rect
from .squares import Square


DESTINATION_FILL = (90, 200, 120, 110)
DESTINATION_BORDER = (40, 140, 70, 200)
SELECTED_FILL = (255, 214, 64, 130)
SELECTED_BORDER = (230, 170, 20, 230)
CHECK_FILL = (210, 30, 30, 232)
CHECK_BORDER = (140, 10, 10, 245)


def _draw_overlay(
    surface: pygame.Surface,
    squares: tuple[Square, ...] | set[Square],
    fill: tuple[int, int, int, int],
    border: tuple[int, int, int, int],
) -> None:
    overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
    for square in squares:
        rect = square_rect(surface, square)
        overlay.fill(fill, rect)
        pygame.draw.rect(overlay, border, rect, width=3)
    surface.blit(overlay, (0, 0))


def draw_destinations(surface: pygame.Surface, squares: set[Square]) -> None:
    _draw_overlay(surface, squares, DESTINATION_FILL, DESTINATION_BORDER)


def draw_selected(surface: pygame.Surface, square: Square) -> None:
    _draw_overlay(surface, (square,), SELECTED_FILL, SELECTED_BORDER)


def draw_check(surface: pygame.Surface, square: Square) -> None:
    _draw_overlay(surface, (square,), CHECK_FILL, CHECK_BORDER)
