import random
import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    # draw asteroid object
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    # update asteroid position
    def update(self, dt):
        self.position += self.velocity * dt

    # split asteroid on shot
    def split(self):
        self.kill()

        if self.radius <=ASTEROID_MIN_RADIUS:
            return

        degree = random.uniform(20, 50)

        new_asteroid_1 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
        new_asteroid_1.velocity = self.velocity.rotate(degree) * 1.2
        new_asteroid_2 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
        new_asteroid_2.velocity = self.velocity.rotate(-degree) * 1.2
