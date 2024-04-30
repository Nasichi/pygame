import pygame
import sys
from player import Player
from enemy import Enemy
import color_defs
from enemy_spawner import EnemySpawner
from Weapon import Weapon

# Initialize Pygame
pygame.init()

FPS = 120

# Screen dimensions
SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

background = pygame.Surface(screen.get_size())
background = background.convert()
background.fill((50, 50, 50))
screen.blit(background, (0, 0))

player = Player(x=SCREEN_WIDTH // 2, y=SCREEN_HEIGHT // 2, image_path="assets/player.bmp")
weapon = Weapon(player.x, player.y, image_path="assets/sword.bmp")


enemy_spawner = EnemySpawner(SCREEN_WIDTH, SCREEN_HEIGHT)

# all_entities_list = []
# all_entities_list.add(weapon)

# Initialize sword

all_sprite_group = pygame.sprite.Group()
all_sprite_group.add(weapon, player)

# Game loop flag
running = True

frame_counter = 0

# Game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left mouse button
                mx, my = pygame.mouse.get_pos()
                weapon.active = True
                weapon.target_x = mx
                weapon.target_y = my

                # weapon.print_attributes()
                

    # Spawning stuff
    enemy = enemy_spawner.random_spawner(0.01)
    if enemy:
        all_sprite_group.add(enemy)

    enemy_spawner.update_enemies(frame_counter=frame_counter)
    # Update all sprites
    # Clear the screen
    # Blit the updates
    all_sprite_group.update()
    all_sprite_group.clear(screen, background)
    all_sprite_group.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

    frame_counter += 1


# Quit Pygame
pygame.quit()
sys.exit()
