from constants import SHOT_RADIUS, LINE_WITDH
from circleshape import CircleShape
import pygame



class Shot(CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(
            screen, 
            pygame.Color((255, 255, 255)), 
            self.position, 
            self.radius, 
            LINE_WITDH
        )

    def update(self, dt):
        self.position += self.velocity * dt 