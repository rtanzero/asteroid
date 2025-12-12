import pygame
import circleshape
import constants
from shot import *

class Player(circleshape.CircleShape):
    shot_cooldown = 0

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.rotation = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def rotate(self, dt):
        self.rotation += constants.PLAYER_TURN_SPEED * dt
    
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * constants.PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def update(self, dt):
        self.shot_cooldown -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
           self.rotate(dt * -1)
        if keys[pygame.K_d]:
           self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(dt * -1)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def shoot(self):
        if self.shot_cooldown > 0: 
            return
        self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
        player_shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        shot_vector = pygame.Vector2(0, 1)
        rotate_vector = shot_vector.rotate(self.rotation)
        rotate_vector *= PLAYER_SHOOT_SPEED
        player_shot.velocity = rotate_vector