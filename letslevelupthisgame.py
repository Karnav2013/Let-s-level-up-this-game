import pygame
import random

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invader - Level Up Game")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

clock = pygame.time.Clock()
FPS = 60

background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

pygame.mixer.music.load("bg_music.mp3")
pygame.mixer.music.play(-1)
hit_sound = pygame.mixer.Sound("hit.wav")

score = 0
font = pygame.font.SysFont(None, 36)

player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT - 80
player_speed = 5
player = pygame.Rect(player_x, player_y, player_size, player_size)

enemy_size = 40
enemy_list = []

for i in range(7):
    enemy_x = random.randint(0, WIDTH - enemy_size)
    enemy_y = random.randint(0, HEIGHT // 2)
    enemy = pygame.Rect(enemy_x, enemy_y, enemy_size, enemy_size)
    enemy_list.append(enemy)

running = True
while running:
    clock.tick(FPS)

    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.x > 0:
        player.x -= player_speed
    if keys[pygame.K_RIGHT] and player.x < WIDTH - player_size:
        player.x += player_speed
    if keys[pygame.K_UP] and player.y > 0:
        player.y -= player_speed
    if keys[pygame.K_DOWN] and player.y < HEIGHT - player_size:
        player.y += player_speed

    pygame.draw.rect(screen, BLUE, player)

    for enemy in enemy_list:
        pygame.draw.rect(screen, RED, enemy)
        if player.colliderect(enemy):
            score += 1
            hit_sound.play()
            enemy.x = random.randint(0, WIDTH - enemy_size)
            enemy.y = random.randint(0, HEIGHT // 2)

    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()