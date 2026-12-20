from functools import lru_cache

import pygame

from .board import DARK_SQUARE, LIGHT_SQUARE, board_rect
from .squares import Square, SquareColor


PANEL_BACKGROUND = (32, 32, 32)
PANEL_BORDER = (200, 200, 200)
PANEL_TEXT = (240, 240, 240)
PANEL_ALERT = (255, 130, 120)
PANEL_MARGIN = 8


@lru_cache(maxsize=None)
def _font(size: int) -> pygame.font.Font:
    return pygame.font.Font(None, size)


def _panel_rect(surface: pygame.Surface) -> pygame.Rect:
    board = board_rect(surface)
    width, height = surface.get_size()
    return pygame.Rect(
        board.right + PANEL_MARGIN,
        PANEL_MARGIN,
        width - board.right - 2 * PANEL_MARGIN,
        height - 2 * PANEL_MARGIN,
    )


def draw_info_panel(
    surface: pygame.Surface,
    square: Square | None,
    turn: SquareColor | None = None,
    draw: bool = False,
) -> None:
    panel = _panel_rect(surface)
    pygame.draw.rect(surface, PANEL_BACKGROUND, panel)
    pygame.draw.rect(surface, PANEL_BORDER, panel, width=2)

    title_font = _font(20)
    value_font = _font(44)
    label_font = _font(18)

    title = title_font.render("SQUARE", True, PANEL_TEXT)
    value = value_font.render(square.notation if square is not None else "-", True, PANEL_TEXT)

    content_height = title.get_height() + 12 + value.get_height()
    if square is not None:
        content_height += 16 + label_font.get_height()
    if turn is not None:
        content_height += (
            16 + label_font.get_height() + 4 + title_font.get_height()
        )
    if draw:
        content_height += 16 + title_font.get_height()

    y = panel.y + max(12, (panel.height - content_height) // 2)
    surface.blit(title, (panel.centerx - title.get_width() // 2, y))
    y += title.get_height() + 12
    surface.blit(value, (panel.centerx - value.get_width() // 2, y))
    y += value.get_height() + 16

    if square is not None:
        label = label_font.render(square.color.value.upper(), True, PANEL_TEXT)
        swatch_size = 14
        row_width = swatch_size + 6 + label.get_width()
        row_x = panel.centerx - row_width // 2
        center_y = y + label_font.get_height() // 2

        color = LIGHT_SQUARE if square.color is SquareColor.WHITE else DARK_SQUARE
        swatch = pygame.Rect(0, 0, swatch_size, swatch_size)
        swatch.center = (row_x + swatch_size // 2, center_y)
        pygame.draw.rect(surface, color, swatch)
        pygame.draw.rect(surface, PANEL_BORDER, swatch, width=1)
        surface.blit(label, (swatch.right + 6, center_y - label.get_height() // 2))
        y += label_font.get_height() + 16

    if turn is not None:
        caption = label_font.render("TURN", True, PANEL_TEXT)
        name = title_font.render(turn.name, True, PANEL_TEXT)
        surface.blit(caption, (panel.centerx - caption.get_width() // 2, y))
        y += label_font.get_height() + 4
        surface.blit(name, (panel.centerx - name.get_width() // 2, y))
        y += title_font.get_height()

    if draw:
        result = title_font.render("DRAW", True, PANEL_ALERT)
        surface.blit(result, (panel.centerx - result.get_width() // 2, y + 16))
