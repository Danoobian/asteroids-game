import pygame
from constants import *
from circleshape import CircleShape


class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    # draw shot object
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    # update shot position
    def update(self, dt):
        self.position += self.velocity * dt
