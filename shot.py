import pygame
import circleshape
from constants import LINE_WIDTH, SHOT_RADIUS

class Shot(circleshape.CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        keys = pygame.key.get_pressed()

        self.position += self.velocity * dt