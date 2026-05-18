import pygame

import player
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, TARGET_FPS
from logger import log_state


def main():
    pygame.init()

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    p = player.Player(x, y)

    clock = pygame.time.Clock()
    dt = 0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        p.update(dt)
        p.draw(screen)

        pygame.display.flip()
        dt = clock.tick(TARGET_FPS) / 1000


if __name__ == "__main__":
    main()
