import pygame as pg

class Player(pg.sprite.Sprite):
    def __init__(self, name, health, x, y):
        super().__init__()
        self.name = name
        self.health = health
        self.idlesprites = [
            pg.image.load("images/slimeidle1.png"),
            pg.image.load("images/slimeidle2.png"),
            pg.image.load("images/slimeidle3.png"),
            pg.image.load("images/slimeidle4.png")
        ]

        self.attacksprites = [
            pg.image.load("images/slimeattack1.png"),
            pg.image.load("images/slimeattack2.png"),
            pg.image.load("images/slimeattack3.png"),
            pg.image.load("images/slimeattack4.png"),
            pg.image.load("images/slimeattack5.png"),
            pg.image.load("images/slimeattack6.png"),
            pg.image.load("images/slimeattack7.png")
        ]

        self.current_sprite = 0
        self.image = self.idlesprites[self.current_sprite]
        self.image_right = self.image
        self.image_left = pg.transform.flip(self.image, True, False)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = 150
        self.facing_left = False
        self.attack_cooldown = 0.25
        self._attack_timer = 0.0

        self.is_attacking = False

    def attack(self):
        if not self.is_attacking and self._attack_timer <= 0:
            self.is_attacking = True
            self.current_sprite = 0.0
            self._attack_timer = self.attack_cooldown

    def update(self, dt):
        if self._attack_timer > 0:
            self._attack_timer -= dt
            if self._attack_timer < 0:
                self._attack_timer = 0

        if self.is_attacking:
            self.speed = 0
            self.current_sprite += 0.5
            if self.current_sprite >= len(self.attacksprites):
                self.current_sprite = 0
                self.is_attacking = False
                self.image = self.idlesprites[0]
            else:
                self.image = self.attacksprites[int(self.current_sprite)]
        else:
            self.speed = 150
            self.current_sprite += 0.2
            if self.current_sprite >= len(self.idlesprites):
                self.current_sprite = 0
            self.image = self.idlesprites[int(self.current_sprite)]

        keys = pg.key.get_pressed()
        if keys[pg.K_w]:
            self.rect.y -= self.speed * dt
        if keys[pg.K_s]:
            self.rect.y += self.speed * dt
        if keys[pg.K_a]:
            self.rect.x -= self.speed * dt
            self.facing_left = True
        if keys[pg.K_d]:
            self.rect.x += self.speed * dt
            self.facing_left = False

        if self.facing_left:
            self.image = pg.transform.flip(self.image, True, False)
