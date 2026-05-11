import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # 1. Log and generate the angle
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)

        # 2. Create the two new velocity vectors
        v1 = self.velocity.rotate(random_angle)
        v2 = self.velocity.rotate(-random_angle)

        # 3. Calculate the new radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # 4. Spawn the two new asteroids
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

        # 5. Set their velocities (scaled up by 1.2)
        asteroid1.velocity = v1 * 1.2
        asteroid2.velocity = v2 * 1.2
