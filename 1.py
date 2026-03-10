import pygame
import random
import math

screen = pygame.display.set_mode((800,500))

background = pygame.image.load('background.png')

player = pygame.image.load('player.png')
playerX = 370
playerY = 380
player_move = 0

enemy = pygame.image.load('enemy.png')
enemyX = random.randint((0,736))
enemyY = random.randint((50,150))
enemy_move = 4

bullet = pygame.image.load('bullet.png')
bulletX = 0
bulletY = 380
bullet_move = 10
bullet_state = "ready"

score = 0
font = pygame.font.Font(None,32)

def show_score():
    text = font.render("score :" + str(score), True, (255,255,255))
    screen.blit((text,(10,10)))

def player(x,y):
    screen.blit(player,(x,y))

def enemy(x,y):
    screen.blit(enemy,(x,y))

def bullet_fire(x,y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet,(x+16,y+10))

def collision(x1,y1,x2,y2):
    distance = math.sqrt((x1-x2)**2 + (y1,y2)**2)
    return distance < 27

running = True

while running:
    screen.fill((0,0,0))
    screen.blit(background(0,0))

    for event in pygame.event.get:
        if event.type == pygame.QUIT:
            running = False