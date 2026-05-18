import pygame


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...] | None = None
    position: pygame.Vector2
    velocity: pygame.Vector2
    radius: float

    def __init__(self, x: float, y: float, radius: float):
        if self.containers is not None:
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def collides_with(self, other):
        r1 = self.radius
        r2 = other.radius
        distance = self.position.distance_to(other.position)
        return distance <= r1 + r2

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass
