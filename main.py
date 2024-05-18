import pygame
import sys
from player import Player
import utils.color_defs as color_defs
import utils.path_defs as path_defs
import utils.config as config
from enemy_spawner import EnemySpawner
from Weapon import Weapon
import collision_manager


# Initialize Pygame
pygame.init()

FPS = config.FPS

# Screen dimensions
SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

background = pygame.Surface(screen.get_size())
background = background.convert()
background.fill(color_defs.BACKGROUND_COLOR)
screen.blit(background, (0, 0))

player = Player(x=SCREEN_WIDTH // 2, y=SCREEN_HEIGHT // 2, image_path=path_defs.PLAYER_ASSET_PATH)
weapon = Weapon(player.x, player.y, image_path=path_defs.SWORD_ASSET_PATH)
player.add_weapon(weapon=weapon)

enemy_spawner = EnemySpawner(SCREEN_WIDTH, SCREEN_HEIGHT)
collision_manager = collision_manager.CollisionManager()

# Group all of sprites in the game to update all of them
all_sprite_group = pygame.sprite.LayeredUpdates()
all_sprite_group.add(weapon, player)

running = True

frame_counter = 0

# Game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        mouse_buttons = pygame.mouse.get_pressed()
        if mouse_buttons[0]:
            if not weapon.is_animation_active:
                print("pew")
                mx, my = pygame.mouse.get_pos()
                weapon.target_x = mx
                weapon.target_y = my
                weapon.is_animation_active = True
                
    # Collision detection
    collision_manager.check_weapon_collision(weapon, enemy_spawner.enemy_sprite_group)
    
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
