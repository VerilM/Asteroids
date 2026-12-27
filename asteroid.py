import pygame
import random
from circleshape import *
from constants import *
from logger import *

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rand_angle = random.uniform(20, 50)
            first_vector = self.velocity.rotate(rand_angle)
            second_vector = self.velocity.rotate(-1 * rand_angle)
            new_raduis = self.radius - ASTEROID_MIN_RADIUS
            asteroid_1 = Asteroid(self.position.x, self.position.y, new_raduis)
            asteroid_2 = Asteroid(self.position.x, self.position.y, new_raduis)
            asteroid_1.velocity = first_vector * 1.2
            asteroid_2.velocity = second_vector * 1.2
            