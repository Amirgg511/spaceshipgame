import pygame
import os
pygame.init()
pygame.font.init()
pygame.mixer.init()

WIDTH,HEIGHT = 900, 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
BORDER = pygame.Rect(WIDTH//2 - 5,0,10,HEIGHT)
BULLET_HIT_SOUND = pygame.mixer.Sound('images/grenade.mp3')
BULLET_FIRE_SOUND = pygame.mixer.Sound('images/gun.mp3')

HEALTH_FONT = pygame.font.SysFont('comicans',40)
WINNER_FONT = pygame.font.SysFont('comicans',100)
yellow_spaceship_image = pygame.image.load("images/yellowship.png")
red_spaceship_image = pygame.image.load("images/redship.png")
yellowspaceship = pygame.transform.rotate(pygame.transform.scale(yellow_spaceship_image,(55,40)),90)
redspaceship = pygame.transform.rotate(pygame.transform.scale(red_spaceship_image,(55,40)),270)

SPACE = pygame.transform.scale(pygame.image.load("images/background.png"),(WIDTH,HEIGHT))
red = pygame.Rect(700,300,40,40)
yellow = pygame.Rect(100,300,40,40)
while True:
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit(0)
    WIN.blit(SPACE,(0,0))
    pygame.draw.rect(WIN,"black",BORDER)
    WIN.blit(yellowspaceship,(yellow.x ,yellow.y))
    WIN.blit(redspaceship,(red.x ,red.y))
    pygame.display.update()