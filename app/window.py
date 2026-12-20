import pygame

from .board import draw_board, square_at
from .const import HEIGHT_WINDOW, WIDTH_WINDOW
from .game import Game
from .highlight import draw_check, draw_destinations, draw_selected
from .panel import draw_info_panel
from .pieces import draw_pieces


def main() -> None:
    pygame.init()

    screen = pygame.display.set_mode((WIDTH_WINDOW, HEIGHT_WINDOW))
    pygame.display.set_caption("CHESS")

    clock = pygame.time.Clock()
    game = Game.new()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                game.click(square_at(screen, event.pos))

        draw_board(screen)
        draw_destinations(screen, game.destinations)
        if game.selected is not None:
            draw_selected(screen, game.selected)
        for king in game.checked_kings():
            draw_check(screen, king)
        draw_pieces(screen, game.position)
        draw_info_panel(
            screen,
            square_at(screen, pygame.mouse.get_pos()),
            game.turn,
            game.draw,
        )
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
