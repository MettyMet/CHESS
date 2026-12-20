import pygame
from .const import HEIGHT_WINDOW, WIDTH_WINDOW


def main() -> None:
    pygame.init()

    screen = pygame.display.set_mode((WIDTH_WINDOW, HEIGHT_WINDOW))
    pygame.display.set_caption("CHESS")

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()


if __name__ == "__main__":
    main()