import pygame
import math

#make our game

pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Zombie Chase")
clock = pygame.time.Clock()

#
BLACK = (0,0,0)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)

player_x, player_y = 400, 300
player_size = 20


zombie_x, zombie_y = 100, 100
zombie_size = 20
zombie_speed = 2

# game loop 

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= 5
    if keys[pygame.K_RIGHT]:
        player_x += 5
    if keys[pygame.K_UP]:
        player_y -= 5
    if keys[pygame.K_DOWN]:
        player_y += 5

    player_x = max(player_size, min(800 - player_size, player_x))
    player_y = max(player_size, min(600 - player_size, player_y))

    dx = player_x - zombie_x 
    dy = player_y - zombie_y

    distance = math.sqrt(dx*dx + dy*dy)

    if distance > 0:
        zombie_x += (dx/ distance) * zombie_speed
        zombie_y += (dy / distance) * zombie_speed

    if distance < player_size + zombie_size:
        screen.fill(BLACK)
        font = pygame.font.Font(None,74)
        text = font.render("GAME OVER HAHA ZOMBIES WIN :P!",True, RED)
        text_rect = text.get_rect(center=(400,300))
        screen.blit(text,text_rect)
        pygame.display.flip()
        pygame.time.wait(2000)
        running = False
        continue
    
    screen.fill(BLACK)
    pygame.draw.rect(screen,GREEN,(player_x - player_size //2,player_y - player_size//2,player_size,player_size))
    pygame.draw.rect(screen,RED,(zombie_x - zombie_size //2,zombie_y - zombie_size//2,zombie_size,zombie_size))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
