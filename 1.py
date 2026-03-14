import pygame
import random
import math

pygame.init()

screen = pygame.display.set_mode((800,500))

background = pygame.image.load("background.png")

player = pygame.image.load("player.png")
playerX = 370
playerY = 380
player_move = 0

enemy = pygame.image.load("enemy.png")
enemyX = random.randint(0,736)
enemyY = random.randint(50,150)
enemy_move = 4

bullet = pygame.image.load("bullet.png")
bulletX = 0
bulletY = 380
bullet_move = 10
bullet_state = "ready"

score = 0
font = pygame.font.Font(None,32)

def show_score():
    text = font.render("score :" + str(score), True, (255,255,255))
    screen.blit(text,(10,10))

def player1(x,y):
    screen.blit(player,(x,y))

def enemy1(x,y):
    screen.blit(enemy,(x,y))

def bullet_fire(x,y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet,(x+16,y+10))

def collision(x1,y1,x2,y2):
    distance = math.sqrt((x1-x2)**2 + (y1-y2)**2)
    return distance < 27

running = True

while running:
    screen.fill((0,0,0))
    screen.blit(background,(0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_move = -5
            if event.key == pygame.K_RIGHT:
                player_move = 5
            if event.key == pygame.K_SPACE and bullet_state == "Ready":
                bulletX = playerX
                bullet_fire(bulletX , bulletY)

        if event.type == pygame.KEYUP:
            player_move = 0

    playerX += player_move
    if playerX <= 0:
        playerX = 0
    if playerX >= 736:
        playerX = 736

    enemyX += enemy_move
    if enemyX <=0 or enemyX >= 736:
        enemy_move *= -1
        enemyY += 40

    if collision(enemyX,enemyY,bulletX,bulletY):
        bulletY = 380
        bullet_state = "ready"
        score += 1
        enemyX = random.randint(0,736)
        enemyY = random.randint(50,150)

    enemy1(enemyX,enemyY)

    if bullet_state == "fire":
        bullet_fire(bulletX,bulletY)
        bulletY -= bullet_move

    if bulletY <= 0:
        bulletY = 380
        bullet_state = "ready"

    player1(playerX,playerY)
    show_score()

pygame.display.update()