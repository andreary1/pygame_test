import pygame as pg
import math

class Enemy(pg.sprite.Sprite):
    def __init__(self, health, x, y):
        super().__init__()
        self.health = health
        self.sprites = [
            pg.image.load("images/evilslimeidle1.png"),
            pg.image.load("images/evilslimeidle2.png"),
            pg.image.load("images/evilslimeidle3.png"),
            pg.image.load("images/evilslimeidle4.png")
        ]
        self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]
        self.image_right = self.image
        self.image_left = pg.transform.flip(self.image, True, False)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = 1.5
        self.facing_left = False

        self.knockback_timer = 0.0
        self.knockback_dx = 0.0
        self.knockback_dy = 0.0

    def update(self, dt):

        self.current_sprite += 0.1

        if self.current_sprite >= len(self.sprites):
            self.current_sprite = 0

        self.image = self.sprites[int(self.current_sprite)]

        if self.facing_left:
            self.image = pg.transform.flip(self.image, True, False)

        if self.knockback_timer > 0:
            self.rect.x += self.knockback_dx * 250 * dt
            self.rect.y += self.knockback_dy * 250 * dt
            self.knockback_timer -= dt

    def follow(self, dx, dy):
        if self.knockback_timer > 0:
            return
        distance = math.hypot(dx, dy)
        if distance != 0:
            direction_x = dx / distance
            direction_y = dy / distance
            self.rect.x += direction_x * self.speed
            self.rect.y += direction_y * self.speed

    def apply_knockback(self, dx, dy, duration=0.20):
        dist = math.hypot(dx, dy)
        if dist == 0:
            return
        self.knockback_dx = dx / dist
        self.knockback_dy = dy / dist
        self.knockback_timer = duration
