import pygame
from .board import draw_board, square_at
from .const import HEIGHT_WINDOW, WIDTH_WINDOW
from .panel import draw_info_panel


def main() -> None:
    pygame.init()

    screen = pygame.display.set_mode((WIDTH_WINDOW, HEIGHT_WINDOW))
    pygame.display.set_caption("CHESS")

    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        draw_board(screen)
        draw_info_panel(screen, square_at(screen, pygame.mouse.get_pos()))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()