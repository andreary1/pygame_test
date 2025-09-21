import tkinter as tk
import random

from player import Player
from enemy import Enemy
import pygame as pg
from tkinter import *
import time

name = ''
def name_entry():
    global name
    name = input.get()
    window.destroy()

window = tk.Tk()
window.title("Name Entry")
window.minsize(width=200, height=200)
window.config(padx=50, pady=50)

my_label = Label(text="I am a label", font=("Arial", 12, "bold"))
my_label.config(text="Enter Your Name")
my_label.grid(column=0, row=0)
my_label.config(padx=20, pady=0)

button = Button(text="Enter", command=name_entry)
button.grid(column=0, row=2)

input = Entry(width=20)
input.grid(column=0, row=1)

window.mainloop()

pg.init()
pg.font.init()

screen = pg.display.set_mode((1280, 720))
cursor = pg.cursors.compile(pg.cursors.textmarker_strings)
pg.mouse.set_cursor(*pg.cursors.arrow)
clock = pg.time.Clock()
running = True
dt = 0

score = 0

white = (255, 255, 255)
font = pg.font.Font(None, 24)

background_img = pg.image.load("images/backgroundgrass.png").convert()

player = Player(name, 10, 640, 360)
player_sprite = pg.sprite.Group(player)

enemy_sprites = pg.sprite.Group()
enemy_sprites.add(Enemy(10, 100, 100))

def random_on_edges(width, height, margin=40):
    side = random.choice(["left", "right", "top", "bottom"])
    if side == "left":
        return -margin, random.randint(-margin, height+margin)
    if side == "right":
        return width+margin, random.randint(-margin, height+margin)
    if side == "top":
        return random.randint(-margin, width+margin), -margin
    return random.randint(-margin, width+margin), height+margin

spawning = pg.USEREVENT + 1
spawn_ms = 5000
pg.time.set_timer(spawning, spawn_ms)

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:
                player.attack()
        elif event.type == spawning:
            if len(enemy_sprites) < 20:
                sx, sy = random_on_edges(1280, 720)
                health = 10
                new_enemy = Enemy(health, sx, sy)
                enemy_sprites.add(new_enemy)

    screen.fill((0, 0, 0))
    player_sprite.update(dt)

    for e in enemy_sprites:
        dx = player.rect.x - e.rect.x
        dy = player.rect.y - e.rect.y
        e.update(dt)
        e.follow(dx, dy)
        e.facing_left = (player.rect.x < e.rect.x)
        if player.rect.colliderect(e.rect) and player.is_attacking:
            e.health -= 2
            e.apply_knockback(-dx, -dy, duration=0.25)
            if e.health == 0:
                e.kill()
                score += 1

    screen.blit(background_img, (0, 0))
    player_sprite.draw(screen)
    enemy_sprites.draw(screen)

    text_name = font.render(name or " ", True, white)
    text_score = font.render(f"score: {score}", True, white)
    screen.blit(text_name, (player.rect.x, player.rect.y))
    screen.blit(text_score, (1200, 30))

    pg.display.flip()

    dt = clock.tick(60) / 1000

pg.quit()